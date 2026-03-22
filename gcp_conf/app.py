from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Dummy Data for 8 Google Cloud Tech talks + 1 Lunch break
schedule_data = [
    {
        "id": "T1",
        "type": "talk",
        "title": "Keynote: The Future of Google Cloud AI",
        "speakers": [
            {"firstName": "Sundar", "lastName": "Pichai", "linkedin": "https://linkedin.com/in/sundarpichai"}
        ],
        "category": ["AI/ML", "Keynote"],
        "description": "An overview of Google's latest advancements in Artificial Intelligence and what's next for Google Cloud AI.",
        "time": "09:00 - 10:00"
    },
    {
        "id": "T2",
        "type": "talk",
        "title": "Scaling Applications with Kubernetes",
        "speakers": [
            {"firstName": "Kelsey", "lastName": "Hightower", "linkedin": "https://linkedin.com/in/kelseyhightower"},
            {"firstName": "Chen", "lastName": "Goldberg", "linkedin": "https://linkedin.com/in/chengoldberg"}
        ],
        "category": ["Infrastructure", "Kubernetes"],
        "description": "Deep dive into best practices for scaling massive applications seamlessly using Google Kubernetes Engine (GKE).",
        "time": "10:15 - 11:15"
    },
    {
        "id": "T3",
        "type": "talk",
        "title": "Serverless Data Engineering on GCP",
        "speakers": [
            {"firstName": "Priyanka", "lastName": "Vergadia", "linkedin": "https://linkedin.com/in/pvergadia"}
        ],
        "category": ["Data", "Serverless"],
        "description": "How to construct fully managed, auto-scaling data pipelines using Dataflow and BigQuery without managing infrastructure.",
        "time": "11:30 - 12:30"
    },
    {
        "id": "B1",
        "type": "break",
        "title": "Lunch Break",
        "speakers": [],
        "category": ["Break"],
        "description": "Enjoy a 60-minute catered lunch and networking session.",
        "time": "12:30 - 13:30"
    },
    {
        "id": "T4",
        "type": "talk",
        "title": "Building Generative AI Apps with Vertex AI",
        "speakers": [
            {"firstName": "Dale", "lastName": "Markowitz", "linkedin": "https://linkedin.com/in/dalemarkowitz"}
        ],
        "category": ["AI/ML", "Generative AI"],
        "description": "A hands-on session on how to build and deploy generative AI applications quickly using Vertex AI and the Gemini API.",
        "time": "13:30 - 14:15"
    },
    {
        "id": "T5",
        "type": "talk",
        "title": "Zero Trust Security with Google BeyondCorp",
        "speakers": [
            {"firstName": "Phil", "lastName": "Venables", "linkedin": "https://linkedin.com/in/philvenables"}
        ],
        "category": ["Security", "Networking"],
        "description": "Ensuring robust enterprise security using a Zero Trust architecture inspired by Google's BeyondCorp.",
        "time": "14:30 - 15:15"
    },
    {
        "id": "T6",
        "type": "talk",
        "title": "Cloud Spanner: Global Consistency at Scale",
        "speakers": [
            {"firstName": "Eric", "lastName": "Brewer", "linkedin": "https://linkedin.com/in/ericbrewer"}
        ],
        "category": ["Databases", "Infrastructure"],
        "description": "Understanding the magic behind Cloud Spanner and how it achieves strict consistency and high availability on a global scale.",
        "time": "15:30 - 16:15"
    },
    {
        "id": "T7",
        "type": "talk",
        "title": "Modern App Dev with Cloud Run",
        "speakers": [
            {"firstName": "Steren", "lastName": "Giannini", "linkedin": "https://linkedin.com/in/steren"}
        ],
        "category": ["Serverless", "App Dev"],
        "description": "Deploying containerized applications in seconds using Google Cloud Run for true serverless environments.",
        "time": "16:30 - 17:15"
    },
    {
        "id": "T8",
        "type": "talk",
        "title": "FinOps: Optimizing Cloud Costs",
        "speakers": [
            {"firstName": "Joe", "lastName": "Daly", "linkedin": "https://linkedin.com/in/joedaly-finops"},
            {"firstName": "Sara", "lastName": "Ramaswamy", "linkedin": "https://linkedin.com/in/sararamaswamy"}
        ],
        "category": ["Management", "FinOps"],
        "description": "Strategies, tools, and best practices to track, manage, and drastically optimize your Google Cloud spend.",
        "time": "17:30 - 18:30"
    }
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/schedule")
def get_schedule():
    return jsonify(schedule_data)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
