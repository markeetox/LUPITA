import { chromium } from "playwright";
import fs from "node:fs";
import path from "node:path";

const baseUrl = process.env.LUPITA_BASE_URL || "https://lupita.fuglymon.com";
const outputDir = process.env.SMOKE_OUTPUT_DIR || "artifacts/frontend-smoke";
fs.mkdirSync(outputDir, { recursive: true });

const failures = [];
const results = [];

async function runViewport(name, viewport, mobile = false) {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    viewport,
    isMobile: mobile,
    hasTouch: mobile,
    deviceScaleFactor: mobile ? 2 : 1
  });
  const page = await context.newPage();
  const pageErrors = [];
  const apiResponses = [];
  page.on("pageerror", error => pageErrors.push(error.message));
  page.on("response", response => {
    if (response.url().includes("/api/v1/") && response.status() >= 400) {
      apiResponses.push({ url: response.url(), status: response.status() });
    }
  });

  try {
    const response = await page.goto(baseUrl, { waitUntil: "domcontentloaded", timeout: 60000 });
    if (!response || !response.ok()) throw new Error("Site navigation failed: " + (response && response.status()));
    // The species checklist is intentionally collapsed until its control is opened.
    // The location control is icon-only and opens a searchable region list.
    await page.locator("#locationToggle").click();
    await page.locator("#regionSearch").fill("South Florida");
    const southFloridaOption = page.locator("#regionOptions [data-region='south_fl']");
    if (await southFloridaOption.count() !== 1) throw new Error("Searchable location picker did not return South Florida");
    await southFloridaOption.click();
    const initialRegion = await page.locator("#regionSelect").inputValue();
    if (initialRegion !== "south_fl") throw new Error("Location picker did not apply the selected region");

    // The fish control is also icon-only and its dropdown filters species as the user types.
    await page.locator("#selectBtn").click();
    await page.waitForFunction(() => {
      const button = document.querySelector("#selectBtn");
      const menu = document.querySelector("#dropdownMenu");
      const search = document.querySelector("#speciesSearch");
      return button && button.getAttribute("aria-expanded") === "true" &&
        menu && !menu.hidden && search && getComputedStyle(search).visibility !== "hidden";
    }, { timeout: 10000 });
    await page.waitForSelector("#checklist input[type='checkbox']", { state: "visible", timeout: 60000 });
    await page.waitForFunction(() => {
      const box = document.querySelector("#checklist");
      return box && box.querySelectorAll("input[type='checkbox']").length >= 100;
    }, { timeout: 60000 });
    const speciesCount = await page.locator("#checklist input[type='checkbox']").count();
    if (speciesCount < 100) throw new Error("Species catalogue did not populate at least 100 entries: " + speciesCount);
    await page.locator("#speciesSearch").fill("Spanish mackerel");
    const spanishRows = page.locator("#checklist .check-item:visible").filter({ hasText: "Spanish mackerel" });
    if (await spanishRows.count() !== 1) throw new Error("Species dropdown search did not isolate Spanish mackerel");
    await spanishRows.click();
    await page.locator("#speciesSearch").fill("");
    await page.locator("#selectBtn").click(); // Close the species menu before testing panel scrolling.

    // Location and species controls remain fixed in the top-left map corner,
    // and their menus use the available screen height down to the bottom edge.
    for (const [button, menu] of [["#locationToggle", "#locationDropdown"], ["#selectBtn", "#dropdownMenu"]]) {
      await page.locator(button).click();
      const geometry = await page.locator(menu).evaluate(node => {
        const rect = node.getBoundingClientRect();
        const buttonNode = document.querySelector(node.id === "locationDropdown" ? "#locationToggle" : "#selectBtn");
        const buttonRect = buttonNode.getBoundingClientRect();
        return {
          menuVisible: !node.hidden,
          menuBottom: rect.bottom,
          viewportHeight: window.innerHeight,
          menuPosition: getComputedStyle(node).position,
          buttonPosition: getComputedStyle(buttonNode).position,
          buttonTop: buttonRect.top,
          buttonLeft: buttonRect.left
        };
      });
      if (!geometry.menuVisible || geometry.menuPosition !== "fixed" || geometry.menuBottom < geometry.viewportHeight - 24) {
        throw new Error("Map filter dropdown does not extend to the bottom of the viewport: " + JSON.stringify(geometry));
      }
      if (mobile && (geometry.buttonPosition !== "fixed" || geometry.buttonTop > 20 || geometry.buttonLeft > 20)) {
        throw new Error("Mobile map filter button is not fixed at the top-left: " + JSON.stringify(geometry));
      }
      await page.locator(button).click();
    }

    if (mobile) {
      await page.locator("#headerDetails > summary").click();
      const topPanelScroll = await page.locator("#topsheet").evaluate(node => {
        const style = getComputedStyle(node);
        const before = node.scrollTop;
        node.scrollTop = node.scrollHeight;
        return {
          overflowY: style.overflowY,
          scrollHeight: node.scrollHeight,
          clientHeight: node.clientHeight,
          scrollTop: node.scrollTop,
          canScroll: node.scrollHeight > node.clientHeight + 2,
          previousScrollTop: before
        };
      });
      if (!["auto", "scroll"].includes(topPanelScroll.overflowY) || !topPanelScroll.canScroll || topPanelScroll.scrollTop <= 0) {
        throw new Error("Expanded mobile top panel is not touch-scrollable: " + JSON.stringify(topPanelScroll));
      }
      await page.locator("#topsheet").evaluate(node => { node.scrollTop = 0; });
      await page.locator("#headerDetails > summary").click();
    }

    await page.waitForFunction(() => {
      const root = document.querySelector("#opportunityContent");
      return root && root.querySelectorAll(".opportunity-card").length > 0;
    }, { timeout: 30000 });

    const cards = page.locator("#opportunityContent .opportunity-card");
    const cardCount = await cards.count();
    if (cardCount < 1 || cardCount > 3) throw new Error("Expected 1-3 Spanish mackerel cards, got " + cardCount);

    const opportunityText = await page.locator("#opportunityContent").innerText();
    if (!opportunityText.toLowerCase().includes("spanish mackerel")) throw new Error("Species name missing from opportunity panel");
    if (!opportunityText.includes("Habitat match")) throw new Error("Habitat-match score label missing");
    if (!opportunityText.includes("Model confidence")) throw new Error("Model confidence label missing");
    if (!opportunityText.includes("Measured input at prediction")) throw new Error("Prediction-time measured buoy context missing");
    if (!opportunityText.includes("not a catch probability")) throw new Error("Habitat-match disclaimer missing");
    if (!opportunityText.includes("current nearby buoy readings are displayed separately")) throw new Error("Prediction-time/current buoy distinction missing");
    await page.screenshot({ path: path.join(outputDir, name + "-opportunities.png"), fullPage: false });

    const beforePan = await page.locator("#opportunityContent .opportunity-meta").allTextContents();
    await page.evaluate(() => map.jumpTo({ center: [-100, 35], zoom: 4 }));
    await page.waitForFunction(previous => {
      const current = Array.from(document.querySelectorAll("#opportunityContent .opportunity-meta")).map(node => node.textContent);
      return current.length > 0 && current.some((value, index) => value !== previous[index]);
    }, beforePan, { timeout: 10000 });
    const afterPan = await page.locator("#opportunityContent .opportunity-meta").allTextContents();

    await cards.first().click();
    await page.waitForFunction(() => {
      const sheet = document.querySelector("#sheet");
      return sheet && sheet.classList.contains("open") && document.querySelector("#sheetBody").textContent.trim().length > 0;
    }, { timeout: 10000 });
    const detailText = await page.locator("#sheetBody").innerText();
    if (!detailText.toLowerCase().includes("spanish mackerel")) throw new Error("Opportunity card did not open its species detail sheet");
    const detailLayout = await page.locator("#sheet").evaluate(node => {
      const rect = node.getBoundingClientRect();
      return {
        x: rect.x, y: rect.y, width: rect.width, height: rect.height,
        viewportWidth: window.innerWidth, viewportHeight: window.innerHeight
      };
    });
    if (mobile) {
      if (detailLayout.width < viewport.width * 0.80 || detailLayout.width > viewport.width * 0.93) {
        throw new Error("Mobile detail drawer width is outside the expected 80-93% range: " + JSON.stringify(detailLayout));
      }
      if (detailLayout.y < viewport.height * 0.06 || detailLayout.y + detailLayout.height > viewport.height * 0.94) {
        throw new Error("Mobile detail drawer does not preserve top/bottom map margins: " + JSON.stringify(detailLayout));
      }
    } else if (detailLayout.width < viewport.width * 0.45 || detailLayout.width > viewport.width * 0.52) {
      throw new Error("Desktop detail drawer is not approximately half-width: " + JSON.stringify(detailLayout));
    }
    await page.screenshot({ path: path.join(outputDir, name + "-area-detail.png"), fullPage: false });
    await page.locator("#sheetClose").click();

    // Verify the live Gopher rockfish result is reported honestly.
    // The current South Florida dataset reports one area today, not zero.
    await page.locator("#selectBtn").click();
    await page.locator("#checklist .check-item").filter({ hasText: "Spanish mackerel" }).click();
    await page.locator("#checklist .check-item").filter({ hasText: "Gopher rockfish" }).click();
    await page.waitForFunction(() => {
      const text = document.body.innerText.toLowerCase();
      return text.includes("gopher rockfish") && text.includes("1 area today");
    }, { timeout: 30000 });

    // Fixed map toolbar order: panel toggle, location, fish, area finder.
    // All four controls share one row and identical button dimensions; area finder is icon-only.
    const toolbar = await page.evaluate(() => {
      const picker = document.querySelector("#floatingPickers");
      const ids = Array.from(picker.children).map(node => node.id);
      const nodes = ["#topTab", "#locationToggle", "#selectBtn", "#areaSearchBtn"].map(sel => document.querySelector(sel));
      const rects = nodes.map(node => { const r = node.getBoundingClientRect(); return { top:r.top, left:r.left, width:r.width, height:r.height, position:getComputedStyle(node).position }; });
      const toggle = document.querySelector("#topTab");
      const toggleTransform = getComputedStyle(toggle.querySelector("svg")).transform;
      const panelOpen = document.body.classList.contains("panel-open");
      return { ids, expectedIds:["topTab","locationPicker","fishMultiSelect","areaSearchBtn"], rects,
        finderIconOnly:!!document.querySelector("#areaSearchBtn svg") && !document.querySelector("#areaSearchBtn span"),
        panelToggleZ:Number(getComputedStyle(toggle).zIndex), panelOpen, toggleTransform,
        toggleRotationCorrect:panelOpen ? toggleTransform === "matrix(1, 0, 0, 1, 0, 0)" : toggleTransform === "matrix(-1, 0, 0, -1, 0, 0)" };
    });
    const sameRow = toolbar.rects.every(r => Math.abs(r.top - toolbar.rects[0].top) < 1);
    const sameSize = toolbar.rects.every(r => Math.abs(r.width - 40) < 1 && Math.abs(r.height - 40) < 1);
    const ordered = JSON.stringify(toolbar.ids) === JSON.stringify(toolbar.expectedIds);
    if (!ordered || !sameRow || !sameSize || !toolbar.finderIconOnly || toolbar.panelToggleZ < 10000 || !toolbar.toggleRotationCorrect) {
      throw new Error("Fixed map toolbar layout/order/rotation is incorrect: " + JSON.stringify(toolbar));
    }

    // Verify the area finder enforces its local-zoom threshold before querying.
    await page.locator("#areaSearchBtn").click();
    await page.waitForFunction(() => {
      const results = document.querySelector("#areaSearchResults");
      return results && !results.hidden && results.innerText.includes("Zoom in closer");
    }, { timeout: 10000 });

    // Search a South Florida viewport at a supported zoom. The result may legitimately
    // contain zero areas; this test verifies the query completes and reports its scope.
    await page.evaluate(() => map.jumpTo({ center: [-80.2, 25.7], zoom: 8 }));
    await page.waitForFunction(() => map.getZoom() >= 7 && map.isStyleLoaded(), { timeout: 15000 });
    await page.locator("#areaSearchBtn").click();
    await page.waitForFunction(() => {
      const button = document.querySelector("#areaSearchBtn");
      const results = document.querySelector("#areaSearchResults");
      return button && !button.disabled && results && !results.hidden;
    }, { timeout: 90000 });
    const areaSearchText = await page.locator("#areaSearchResults").innerText();
    if (!areaSearchText.includes("In this map area")) {
      throw new Error("Area finder did not render its map-area result heading: " + areaSearchText.slice(0, 500));
    }
    const areaPanel = await page.locator("#areaSearchResults").evaluate(node => {
      const r=node.getBoundingClientRect();
      return { bottom:r.bottom, viewportHeight:innerHeight, closeButton:!!node.querySelector(".area-search-close"),
        position:getComputedStyle(node).position };
    });
    if (areaPanel.position !== "fixed" || areaPanel.viewportHeight-areaPanel.bottom > 18 || !areaPanel.closeButton) {
      throw new Error("Area results are not bottom-aligned or closable: " + JSON.stringify(areaPanel));
    }
    const modeledSpeciesResults = await page.locator("#areaSearchResults [data-area-species]").count();
    await page.screenshot({ path: path.join(outputDir, name + "-area-search.png"), fullPage: false });

    // A tap on a mapped fish area should open its full detail drawer immediately,
    // rather than requiring the small preview card as an extra step.
    await page.evaluate(() => map.jumpTo({ center: [-80.2, 25.7], zoom: 8 }));
    await page.waitForTimeout(700);
    const mapTarget = await page.evaluate(() => {
      const layers = ["spots-contour-core", "spots-contour-mid", "spots-contour-outer"];
      const features = map.queryRenderedFeatures({ layers: layers.filter(id => map.getLayer(id)) });
      const feature = features.find(item => item.properties && item.properties.spotId);
      if (!feature) return null;
      const point = map.project(feature.geometry.coordinates);
      return { x: point.x, y: point.y, spotId: feature.properties.spotId };
    });
    if (!mapTarget) throw new Error("No rendered fish-area marker was available for direct map-tap testing");
    await page.mouse.click(mapTarget.x, mapTarget.y);
    await page.waitForFunction(() => {
      const sheet = document.querySelector("#sheet");
      return sheet && sheet.classList.contains("open") &&
        document.querySelector("#sheetBody").textContent.toLowerCase().includes("spanish mackerel");
    }, { timeout: 10000 });
    await page.locator("#sheetClose").click();

    if (mobile) {
      const toggleStyle = await page.locator("#topTab").evaluate(node => ({
        zIndex: Number(getComputedStyle(node).zIndex),
        visible: node.getBoundingClientRect().width > 0 && node.getBoundingClientRect().height > 0
      }));
      if (!toggleStyle.visible || toggleStyle.zIndex < 10000) {
        throw new Error("Mobile top-panel toggle is not above the interface: " + JSON.stringify(toggleStyle));
      }
      // Outside taps close the panel; the floating toggle can reopen it.
      await page.mouse.click(190, Math.round(viewport.height * 0.86));
      await page.waitForFunction(() => document.querySelector("#topsheet").classList.contains("closed"), { timeout: 5000 });
      await page.locator("#topTab").click();
      await page.waitForFunction(() => !document.querySelector("#topsheet").classList.contains("closed"), { timeout: 5000 });
    }

    // Confirm the top panel spans the viewport and neither it nor the page creates
    // horizontal scrolling at desktop or mobile sizes.
    const layout = await page.evaluate(() => {
      const sheet = document.querySelector("#topsheet");
      const style = getComputedStyle(sheet);
      const rect = sheet.getBoundingClientRect();
      return {
        viewportWidth: window.innerWidth,
        viewportHeight: window.innerHeight,
        topSheetX: rect.x,
        floatingAlertsOutsideHeader: !sheet.contains(document.querySelector("#floatingAlerts")),
        locationPickerCount: document.querySelectorAll("#locationToggle").length,
        speciesPickerCount: document.querySelectorAll("#selectBtn").length,
        topSheetWidth: rect.width,
        documentScrollWidth: document.documentElement.scrollWidth,
        topSheetScrollWidth: sheet.scrollWidth,
        topSheetClientWidth: sheet.clientWidth,
        sheetHeight: rect.height,
        maxHeight: style.maxHeight,
        overflowY: style.overflowY,
        scrollHeight: sheet.scrollHeight,
        clientHeight: sheet.clientHeight
      };
    });
    if (layout.topSheetWidth < layout.viewportWidth - 2) {
      throw new Error("Top control panel is not full width: " + JSON.stringify(layout));
    }
    if (!layout.floatingAlertsOutsideHeader || layout.locationPickerCount !== 1 || layout.speciesPickerCount !== 1) {
      throw new Error("Header picker or floating-alert structure is incorrect: " + JSON.stringify(layout));
    }
    if (layout.sheetHeight > 260) throw new Error("Compact header is unexpectedly tall: " + JSON.stringify(layout));
    if (layout.documentScrollWidth > layout.viewportWidth + 1 || layout.topSheetScrollWidth > layout.topSheetClientWidth + 1) {
      throw new Error("Unexpected horizontal overflow: " + JSON.stringify(layout));
    }
    if (mobile) {
      if (layout.sheetHeight > viewport.height * 0.9) throw new Error("Mobile control sheet exceeds 90% of viewport");
      if (!["visible", "auto", "scroll"].includes(layout.overflowY)) throw new Error("Unexpected compact-header overflow mode: " + layout.overflowY);
    }

    await page.screenshot({ path: path.join(outputDir, name + ".png"), fullPage: false });
    if (pageErrors.length) throw new Error("Uncaught browser errors: " + pageErrors.join(" | "));
    if (apiResponses.length) throw new Error("API request failures: " + JSON.stringify(apiResponses));

    results.push({
      viewport: name,
      speciesCount,
      initialRegion,
      spanishMackerelCards: cardCount,
      measuredContextShown: true,
      mapPanRefreshesDistances: beforePan.some((value, index) => value !== afterPan[index]),
      cardOpensDetailSheet: true,
      mapTapOpensFishDetailDirectly: true,
      mobileTopPanelScrollsAndOutsideTapCloses: mobile,
      gopherRockfishOneAreaReported: true,
      layout
    });
  } catch (error) {
    failures.push({ viewport: name, error: error.message, pageErrors, apiResponses });
    try { await page.screenshot({ path: path.join(outputDir, name + "-failure.png"), fullPage: false }); } catch {}
  } finally {
    await context.close();
    await browser.close();
  }
}

await runViewport("desktop", { width: 1440, height: 1000 }, false);
await runViewport("mobile", { width: 390, height: 844 }, true);

fs.writeFileSync(path.join(outputDir, "results.json"), JSON.stringify({ baseUrl, results, failures }, null, 2));
console.log(JSON.stringify({ baseUrl, results, failures }, null, 2));
if (failures.length) process.exit(1);
