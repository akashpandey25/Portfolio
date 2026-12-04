import subprocess
import os
import tempfile

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Akash Pandey - Resume</title>
<style>
  @page {
    size: letter;
    margin: 8.5mm 14mm 8.5mm 14mm;
  }
  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    color: #1f2937;
    font-size: 8.65pt;
    line-height: 1.3;
    background: #ffffff;
    -webkit-print-color-adjust: exact;
  }
  .header {
    text-align: center;
    margin-bottom: 6px;
  }
  .name {
    font-size: 20.5pt;
    font-weight: 700;
    color: #111827;
    letter-spacing: 0.4px;
    text-transform: uppercase;
    margin-bottom: 2px;
  }
  .contact {
    font-size: 7.95pt;
    color: #4b5563;
    white-space: nowrap;
  }
  .contact a, .link {
    color: #0369a1;
    text-decoration: underline;
  }
  .section-title {
    font-size: 9.5pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #111827;
    border-bottom: 1.2px solid #111827;
    padding-bottom: 1.5px;
    margin-top: 7px;
    margin-bottom: 3.5px;
  }
  .summary-text {
    font-size: 8.5pt;
    color: #374151;
    line-height: 1.32;
    text-align: justify;
  }
  .skills-container {
    display: flex;
    flex-direction: column;
    gap: 1.5px;
    font-size: 8.45pt;
    color: #374151;
  }
  .skills-row strong {
    color: #111827;
    font-weight: 600;
  }
  .entry-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-top: 2.5px;
  }
  .entry-title {
    font-size: 8.9pt;
    font-weight: 700;
    color: #111827;
  }
  .entry-date {
    font-size: 8.4pt;
    color: #4b5563;
    font-weight: 500;
  }
  .entry-sub {
    font-size: 8.45pt;
    font-weight: 500;
    color: #374151;
    margin-bottom: 2px;
  }
  ul.bullets {
    margin-left: 16px;
  }
  ul.bullets li {
    font-size: 8.45pt;
    color: #374151;
    line-height: 1.3;
    margin-bottom: 1.8px;
    text-align: justify;
  }
  ul.bullets li strong {
    color: #111827;
  }
</style>
</head>
<body>

  <div class="header">
    <div class="name">Akash Pandey</div>
    <div class="contact">
      Kolkata, India &nbsp;|&nbsp;
      <a href="mailto:akashpandey00480@gmail.com">akashpandey00480@gmail.com</a> &nbsp;|&nbsp;
      <a href="tel:+918825279154">+91 8825279154</a> &nbsp;|&nbsp;
      LinkedIn: <a href="https://www.linkedin.com/in/akashpandey18/" target="_blank">linkedin.com/in/akashpandey18/</a> &nbsp;|&nbsp;
      GitHub: <a href="https://github.com/akashpandey25" target="_blank">github.com/akashpandey25</a>
    </div>
  </div>

  <div class="section-title">Professional Summary</div>
  <p class="summary-text">
    Frontend Software Engineer with nearly 2 years of professional experience developing modern, scalable web applications using React.js, JavaScript (ES6+), and contemporary frontend technologies. Experienced in building reusable component architectures, interactive data visualizations, complex dashboards, REST API integrations, and data-intensive user interfaces. Currently contributing to a Cyber Threat Intelligence platform built on OpenCTI, working with STIX 2.1 data, graph exploration, and relationship visualization using React and D3.js. Strong foundation in Data Structures and Algorithms, with additional full-stack development experience using Node.js, Express.js, and PostgreSQL. Focused on writing maintainable code, developing responsive interfaces, and delivering reliable software in Agile environments.
  </p>

  <div class="section-title">Technical Skills</div>
  <div class="skills-container">
    <div class="skills-row"><strong>Programming Languages:</strong> JavaScript (ES6+), Core Java, SQL</div>
    <div class="skills-row"><strong>Frontend Technologies:</strong> React.js, HTML5, CSS3, Tailwind CSS, React Hooks, Redux</div>
    <div class="skills-row"><strong>Frontend Engineering:</strong> Component-Based Architecture, Reusable Components, Frontend Architecture, Responsive Web Design</div>
    <div class="skills-row"><strong>Backend Technologies:</strong> Node.js, Express.js, REST APIs</div>
    <div class="skills-row"><strong>Databases:</strong> PostgreSQL, MySQL</div>
    <div class="skills-row"><strong>Development Tools:</strong> Git, GitHub, Postman, VS Code, Antigravity</div>
    <div class="skills-row"><strong>AI-Assisted Development:</strong> Claude Code, OpenAI Codex, AI-Assisted Coding, Debugging and Development</div>
    <div class="skills-row"><strong>Computer Science Fundamentals:</strong> Object-Oriented Programming (OOP), Data Structures and Algorithms, Database Management Systems</div>
  </div>

  <div class="section-title">Professional Experience</div>
  <div class="entry-header">
    <div class="entry-title">Frontend Software Engineer</div>
    <div class="entry-date">September 2024 – Present</div>
  </div>
  <div class="entry-sub">Genetic Web Technologies Pvt. Ltd. &nbsp;|&nbsp; Remote</div>
  <ul class="bullets">
    <li>Develop and maintain a React-based Cyber Threat Intelligence (CTI) platform built on OpenCTI, enabling security analysts to search, investigate, visualize, and enrich STIX 2.1 threat intelligence data.</li>
    <li>Develop an interactive STIX graph explorer using React.js and D3.js, supporting multi-hop relationship exploration, node expansion, and interactive force-directed graph visualizations.</li>
    <li>Implement IP address, domain, URL, and file hash search workflows with STIX object resolution, data transformation, aggregation, and graph traversal through FastAPI backend services.</li>
    <li>Implement multi-hop Breadth-First Search (BFS) traversal, entity deduplication, and graph-size limiting to support efficient retrieval of related STIX entities.</li>
    <li>Build reusable React and Material UI components for dashboards, interactive filters, charts, and data-driven interfaces.</li>
    <li>Implement server-side pagination and filtering for large Indicator of Compromise (IOC) and threat intelligence report datasets using React Query.</li>
    <li>Integrate REST APIs and manage asynchronous application data to deliver responsive and maintainable user interfaces.</li>
    <li>Collaborate with cross-functional teams in Agile development sprints, following Git feature-branch workflows and iterative development practices.</li>
  </ul>

  <div class="section-title">Projects</div>
  <div class="entry-header">
    <div class="entry-title">Gym Buddy – Workout Planning and Tracking Application</div>
    <div class="entry-date"><a href="https://github.com/akashpandey25/gymbuddy" class="link" target="_blank">GitHub</a></div>
  </div>
  <div class="entry-sub"><strong>Technologies:</strong> React.js, Vite, Node.js, Express.js, REST APIs, PostgreSQL, Supabase</div>
  <ul class="bullets">
    <li>Developed a full-stack workout planning and tracking application using React.js, Vite, Node.js, and PostgreSQL.</li>
    <li>Built a custom workout generation engine supporting more than 65 exercises and dynamic, time-based workout planning across four difficulty levels.</li>
    <li>Implemented a muscle-group conflict scoring system to dynamically replace exercises based on muscle-group overlap and equipment requirements.</li>
    <li>Developed workout session logging functionality using Supabase to store generated workout plans and associated session information in a structured database.</li>
    <li>Designed reusable frontend components and integrated REST APIs to support workout generation, tracking, and application workflows.</li>
  </ul>

  <div class="section-title">Education</div>
  <div class="entry-header">
    <div class="entry-title">Bachelor of Technology (B.Tech) – Computer Science and Engineering</div>
    <div class="entry-date">2020 – 2024</div>
  </div>
  <div class="entry-sub">Siliguri Institute of Technology, West Bengal &nbsp;|&nbsp; CGPA: 8.73 / 10</div>

  <div class="section-title">Achievements</div>
  <ul class="bullets">
    <li>Solved 300+ Data Structures and Algorithms problems across <a href="https://leetcode.com/u/akashpandey00480/" class="link" target="_blank">LeetCode</a> and <a href="https://www.geeksforgeeks.org/profile/akashpandey00480?tab=activity" class="link" target="_blank">GeeksforGeeks</a>.</li>
  </ul>

</body>
</html>
"""

def generate():
    html_path = os.path.abspath('public/resume.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(HTML_CONTENT)

    chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    browser_path = chrome_path if os.path.exists(chrome_path) else edge_path
    html_url = 'file:///' + html_path.replace('\\', '/')
    output_pdf = os.path.abspath('public/Akash_Pandey_Resume.pdf')

    with tempfile.TemporaryDirectory() as user_data_dir:
        cmd = [
            browser_path,
            '--headless=new',
            '--disable-gpu',
            '--no-pdf-header-footer',
            f'--user-data-dir={user_data_dir}',
            f'--print-to-pdf={output_pdf}',
            html_url
        ]
        subprocess.run(cmd, check=True)
    print("SUCCESS: Generated PDF at", output_pdf)
    print("PDF File Size:", os.path.getsize(output_pdf))

if __name__ == '__main__':
    generate()
