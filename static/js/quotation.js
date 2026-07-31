// =============================
// QuoteCraft Proposal Renderer
// =============================

const quotation = JSON.parse(localStorage.getItem("quotation"));

if (!quotation) {
    window.location.href = "/";
}

// ----------------------------
// Proposal ID
// ----------------------------

document.getElementById("quoteId").textContent =
    quotation.quote_id;

// ----------------------------
// Basic Details
// ----------------------------

document.getElementById("clientName").textContent =
    quotation.client || "Client";

document.getElementById("projectType").textContent =
    quotation.project + " Development";

document.getElementById("projectCost").textContent =
    "₹" + quotation.total.toLocaleString();

document.getElementById("timeline").textContent =
    quotation.timeline + " Days";

document.getElementById("complexity").textContent =
    quotation.complexity;

document.getElementById("priority").textContent =
    quotation.urgency;

document.getElementById("pages").textContent =
    quotation.pages;

// ----------------------------
// Cost Breakdown
// ----------------------------

const breakdownTable =
    document.getElementById("breakdownTable");

quotation.breakdown.forEach(item => {

    breakdownTable.innerHTML += `
        <tr>
            <td>${item.name}</td>
            <td class="amount">
                ₹${item.cost.toLocaleString()}
            </td>
        </tr>
    `;

});

breakdownTable.innerHTML += `

<tr>

<td>

GST (18%)

</td>

<td class="amount">

₹${quotation.gst.toLocaleString()}

</td>

</tr>

<tr class="total-row">

<td>

Grand Total

</td>

<td class="amount">

₹${quotation.total.toLocaleString()}

</td>

</tr>

`;

// ----------------------------
// Recommendations
// ----------------------------

const recommendationBox =
    document.getElementById("recommendations");

if (quotation.recommendations.length === 0) {

    recommendationBox.innerHTML = `

    <div class="rec-card">

        Your selected requirements are
        technically consistent.

    </div>

    `;

}

else {

    quotation.recommendations.forEach(tip => {

        recommendationBox.innerHTML += `

        <div class="rec-card">

            ${tip}

        </div>

        `;

    });

}

// ----------------------------
// Tech Stack
// ----------------------------

document.getElementById("frontend").textContent =
    quotation.stack.frontend;

document.getElementById("backend").textContent =
    quotation.stack.backend;

document.getElementById("database").textContent =
    quotation.stack.database;

document.getElementById("deployment").textContent =
    quotation.stack.deployment;

// ----------------------------
// Download
// ----------------------------

document
.getElementById("downloadBtn")
.addEventListener("click", async () => {

    const response = await fetch("/download-pdf", {

        method: "POST",

        headers: {

            "Content-Type": "application/json"

        },

        body: JSON.stringify(quotation)

    });

    const blob = await response.blob();

    const url = window.URL.createObjectURL(blob);

    const a = document.createElement("a");

    a.href = url;

    a.download = "QuoteCraft-Proposal.pdf";

    a.click();

    window.URL.revokeObjectURL(url);

});