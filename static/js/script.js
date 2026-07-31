// ============================
// QuoteCraft Live Estimator
// ============================

// Pricing Rules

const PROJECT_PRICES = {
    "Portfolio": 10000,
    "Business": 20000,
    "E-Commerce": 40000,
    "Web Application": 60000
};

const FEATURE_PRICES = {
    responsive: 3000,
    authentication: 5000,
    database: 6000,
    admin_panel: 7000,
    payment: 8000,
    seo: 4000,
    hosting: 3000
};

const BASE_TIMELINE = {
    "Portfolio": 7,
    "Business": 12,
    "E-Commerce": 20,
    "Web Application": 30
};

// ----------------------------
// Elements
// ----------------------------

const form = document.getElementById("quoteForm");

const project = document.getElementById("projectType");

const pages = document.getElementById("pages");

const urgency = document.getElementById("urgency");

const livePrice = document.getElementById("livePrice");

const totalCost = document.getElementById("totalCost");

const gstCost = document.getElementById("gstCost");

const timeline = document.getElementById("timeline");

const complexity = document.getElementById("complexity");

// ----------------------------
// Animate Price
// ----------------------------

function animateValue(element, start, end, duration = 500) {

    let startTime = null;

    function animation(currentTime) {

        if (!startTime) startTime = currentTime;

        const progress = Math.min((currentTime - startTime) / duration, 1);

        const value = Math.floor(progress * (end - start) + start);

        element.textContent = "₹" + value.toLocaleString();

        if (progress < 1) {

            requestAnimationFrame(animation);

        }

    }

    requestAnimationFrame(animation);

}

// ----------------------------
// Complexity
// ----------------------------

function getComplexity(total) {

    if (total < 30000)
        return "Low";

    if (total < 70000)
        return "Medium";

    return "High";

}

// ----------------------------
// Live Calculation
// ----------------------------

function updateEstimate() {

    // Base values
    let subtotal = PROJECT_PRICES[project.value];
    let totalTimeline = BASE_TIMELINE[project.value];

    const pageCount = Number(pages.value);

    // Cost Breakdown container
    const breakdown = document.getElementById("costBreakdown");

    // Reset breakdown
    breakdown.innerHTML = `
        <div class="estimate-row">
            <span>Base Website</span>
            <strong>₹${PROJECT_PRICES[project.value].toLocaleString()}</strong>
        </div>
    `;

    // -----------------------
    // Extra Pages
    // -----------------------

    if (pageCount > 5) {

        const extraCost = (pageCount - 5) * 800;

        subtotal += extraCost;

        totalTimeline += (pageCount - 5);

        breakdown.innerHTML += `
            <div class="estimate-row">
                <span>Extra Pages (${pageCount - 5})</span>
                <strong>₹${extraCost.toLocaleString()}</strong>
            </div>
        `;

    }

    // -----------------------
    // Features
    // -----------------------

    document
        .querySelectorAll(".feature-grid input:checked")
        .forEach(box => {

            subtotal += FEATURE_PRICES[box.value];

            breakdown.innerHTML += `
                <div class="estimate-row">
                    <span>${box.parentElement.textContent.trim()}</span>
                    <strong>₹${FEATURE_PRICES[box.value].toLocaleString()}</strong>
                </div>
            `;

        });

    // -----------------------
    // Urgency
    // -----------------------

    if (urgency.value === "Urgent") {

        subtotal *= 1.20;

        totalTimeline = Math.max(
            3,
            Math.round(totalTimeline * 0.75)
        );

        breakdown.innerHTML += `
            <div class="estimate-row">
                <span>Urgent Delivery</span>
                <strong>+20%</strong>
            </div>
        `;

    }

    subtotal = Math.round(subtotal);

    const gst = Math.round(subtotal * 0.18);

    const total = subtotal + gst;

    // -----------------------
    // Animate Price
    // -----------------------

    const currentPrice =
        Number(
            livePrice.textContent.replace(/[₹,]/g, "")
        ) || 0;

    animateValue(
        livePrice,
        currentPrice,
        total
    );

    // -----------------------
    // Update UI
    // -----------------------

    gstCost.textContent =
        "₹" + gst.toLocaleString();

    totalCost.textContent =
        "₹" + total.toLocaleString();

    timeline.textContent =
        totalTimeline + " Days";

    complexity.textContent =
        getComplexity(total);

}

// ----------------------------
// Live Updates
// ----------------------------

project.addEventListener("change", updateEstimate);

pages.addEventListener("input", updateEstimate);

urgency.addEventListener("change", updateEstimate);

document
    .querySelectorAll(".feature-grid input")
    .forEach(box => {

        box.addEventListener("change", updateEstimate);

    });

// Initial Load

updateEstimate();

// ----------------------------
// Submit Form
// ----------------------------

form.addEventListener("submit", async function (e) {

    e.preventDefault();

    const client = document
        .getElementById("clientName")
        .value
        .trim();

    if (client === "") {

        alert("Please enter the client name.");

        return;

    }

    const features = [];

    document
        .querySelectorAll(".feature-grid input:checked")
        .forEach(box => {

            features.push(box.value);

        });

    const payload = {

        client: client,

        project: project.value,

        pages: Number(pages.value),

        urgency: urgency.value,

        features: features

    };

    try {

        const response = await fetch("/api/quote", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify(payload)

        });

        const result = await response.json();

        if (result.success) {

            localStorage.setItem(
                "quotation",
                JSON.stringify(result.quotation)
            );

            window.location.href = "/quotation";

        } else {

            alert(result.message);

        }

    } catch (error) {

        alert("Something went wrong!");

        console.error(error);

    }

});