import random

# A dictionary of colors and their "moods"
color_data = {
    "Crimson": {"hex": "#DC143C", "desc": "a strong, bright, deep red color."},
    "SkyBlue": {"hex": "#87CEEB", "desc": "a calm color that resembles the midday sky."},
    "GoldenRod": {"hex": "#DAA520", "desc": "a warm, earthy yellow like ripening wheat."},
    "SlateGrey": {"hex": "#708090", "desc": "a cool, balanced grey with a hint of blue."},
    "ForestGreen": {"hex": "#228B22", "desc": "a rich, deep green like a thick woodland."}
}

# The HTML, CSS, and JS combined
html_template = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Color Explorer</title>
    <style>
        body {{
            font-family: 'Segoe UI', sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            margin: 0;
            background-color: #f4f4f4;
        }}

        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(100px, 1fr));
            gap: 20px;
            width: 80%;
            max-width: 600px;
        }}

        .color-box {{
            height: 100px;
            border-radius: 12px;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
            border: 4px solid white;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
        }}

        .color-box:hover {{
            transform: translateY(-5px);
            box-shadow: 0 8px 20px rgba(0,0,0,0.15);
        }}

        #description-panel {{
            margin-top: 40px;
            padding: 20px;
            background: white;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.05);
            min-height: 50px;
            width: 300px;
            text-align: center;
        }}
    </style>
</head>
<body>

    <h1>Click a color!</h1>

    <div class="grid">
        {"".join([f'<div class="color-box" style="background-color: {v["hex"]}" onclick="showDesc(\'{k}\', \'{v["desc"]}\')"></div>' for k, v in color_data.items()])}
    </div>

    <div id="description-panel">
        <p id="text">Click a square to see its description.</p>
    </div>

    <script>
        // JAVASCRIPT: This runs in your browser when you click
        function showDesc(name, info) {{
            const display = document.getElementById('text');
            display.innerHTML = "<strong>" + name + "</strong> is " + info;
        }}
    </script>

</body>
</html>
"""

with open("index.html", "w") as f:
    f.write(html_template)

print("Project created! Open index.html")