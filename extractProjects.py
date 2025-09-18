
# --- Example usage ---
resume_text = """
To-Do List App
 • Built using JavaScript, Node.js, Express, and MongoDB.
 • CRUD operations with persistent MongoDB storage.

Amazon Clone
 • WebUI clone using HTML and CSS.
 • Practiced responsive layout and e-commerce structure.

Weather App (MERN)
 • Real-time weather data with city search.
 • Responsive design with optional user authentication.

Notes App
 • React app with Local Storage version and MERN version.
 • Supports dark mode, search, multi-device sync.

Payment Gateway Integration App
 • Stripe-based e-commerce checkout using MERN stack.
 • Handles cart, secure payments, real-time status.
"""

def extract_structured_projects(resume_text):
    projects = []
    lines = resume_text.splitlines()
    
    current_project = None
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # If line looks like a project name (no "•")
        if "•" not in line:
            # Save previous project before starting a new one
            if current_project:
                projects.append(current_project)
            
            current_project = {
                "title": line,
                "descriptions": []
            }
        
        # If line starts with bullet → description
        elif "•" in line and current_project:
            desc = line.replace("•", "").strip()
            current_project["descriptions"].append(desc)
    
    # Add last project
    if current_project:
        projects.append(current_project)
    
    return projects

projects=extract_structured_projects(resume_text)

for p in projects:
    print(p["title"])