from .pricing_rules import PROJECT_PRICES
from .pricing_rules import FEATURE_PRICES
from .pricing_rules import BASE_TIMELINE

GST = 0.18

FEATURE_NAMES = {
    "responsive": "Responsive Design",
    "authentication": "Authentication System",
    "database": "Database Integration",
    "admin_panel": "Admin Dashboard",
    "payment": "Payment Gateway",
    "seo": "SEO Optimization",
    "hosting": "Hosting Setup"
}


def get_complexity(total):

    if total < 30000:
        return "Low"

    elif total < 70000:
        return "Medium"

    return "High"


def get_stack(project):

    stacks = {

        "Portfolio": {

            "frontend": "HTML • CSS • JavaScript",

            "backend": "Flask",

            "database": "None",

            "deployment": "Netlify / Render"

        },

        "Business": {

            "frontend": "HTML • CSS • JavaScript",

            "backend": "Flask",

            "database": "SQLite",

            "deployment": "Render"

        },

        "E-Commerce": {

            "frontend": "HTML • CSS • JavaScript",

            "backend": "Flask",

            "database": "SQLite",

            "deployment": "Render"

        },

        "Web Application": {

            "frontend": "React",

            "backend": "Flask REST API",

            "database": "PostgreSQL",

            "deployment": "Docker"

        }

    }

    return stacks[project]


def generate_recommendations(project, features):

    tips = []

    if project == "Portfolio":

        if "payment" in features:

            tips.append(
                "Payment Gateway is uncommon for portfolio websites."
            )

        if "admin_panel" in features:

            tips.append(
                "Admin Panel is rarely required for portfolio websites."
            )

    if project == "E-Commerce":

        if "database" not in features:

            tips.append(
                "E-Commerce websites usually require a database."
            )

    if project == "Web Application":

        if "authentication" not in features:

            tips.append(
                "Authentication is recommended for web applications."
            )

    return tips


def generate_quote(data):

    project = data["project"]

    pages = int(data["pages"])

    features = data["features"]

    urgency = data["urgency"]

    subtotal = PROJECT_PRICES[project]

    breakdown = []

    breakdown.append({

        "name": project + " Website",

        "cost": PROJECT_PRICES[project]

    })

    if pages > 5:

        page_cost = (pages - 5) * 800

        subtotal += page_cost

        breakdown.append({

            "name": "Extra Pages",

            "cost": page_cost

        })

    for feature in features:

        cost = FEATURE_PRICES.get(feature, 0)

        subtotal += cost

        breakdown.append({

            "name": FEATURE_NAMES[feature],

            "cost": cost

        })

    timeline = BASE_TIMELINE[project]

    timeline += max(0, pages - 5)

    if urgency == "Urgent":

        subtotal *= 1.20

        breakdown.append({

            "name": "Urgent Delivery",

            "cost": round(subtotal * 0.20)

        })

        timeline = max(3, int(timeline * 0.75))

    gst = subtotal * GST

    total = subtotal + gst

    return {

        "client": data["client"],

        "project": project,

        "pages": pages,

        "features": features,

        "urgency": urgency,

        "timeline": timeline,

        "complexity": get_complexity(total),

        "subtotal": round(subtotal),

        "gst": round(gst),

        "total": round(total),

        "breakdown": breakdown,

        "recommendations": generate_recommendations(

            project,

            features

        ),

        "stack": get_stack(project)

    }