import zipfile

# Define the content for each file
files = {
    "about.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Your Name - About Me</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- Auto-Hiding Header -->
  <header id="header">
    <div class="container">
      <nav>
        <ul>
          <li><a href="about.html" class="active">About Me</a></li>
          <li><a href="projects.html">Projects</a></li>
          <li><a href="resources.html">Resources</a></li>
          <li><a href="contact.html">Contact Me</a></li>
        </ul>
      </nav>
    </div>
  </header>
  <!-- About Me Section -->
  <main>
    <section id="about">
      <div class="container">
        <h1>Your Name</h1>
        <p>Welcome! I am a [your profession] passionate about [your passion]. Here, I share my story, skills, and experiences.</p>
        <img src="profile.jpg" alt="Profile Picture">
      </div>
    </section>
  </main>
  <!-- Footer -->
  <footer>
    <div class="container">
      <p>&copy; 2025 Your Name. All rights reserved.</p>
    </div>
  </footer>
  <!-- JavaScript for Auto-Hiding Header -->
  <script>
    let lastScrollTop = 0;
    const header = document.getElementById("header");
    window.addEventListener("scroll", () => {
      let scrollTop = window.pageYOffset || document.documentElement.scrollTop;
      if (scrollTop > lastScrollTop) {
          header.classList.add("hidden");
      } else {
          header.classList.remove("hidden");
      }
      lastScrollTop = scrollTop;
    });
  </script>
</body>
</html>""",
    "projects.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Your Name - Projects</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- Auto-Hiding Header -->
  <header id="header">
    <div class="container">
      <nav>
        <ul>
          <li><a href="about.html">About Me</a></li>
          <li><a href="projects.html" class="active">Projects</a></li>
          <li><a href="resources.html">Resources</a></li>
          <li><a href="contact.html">Contact Me</a></li>
        </ul>
      </nav>
    </div>
  </header>
  <!-- Projects Section -->
  <main>
    <section id="projects">
      <div class="container">
        <h1>Projects</h1>
        <p>Here are some of my recent works:</p>
        <div class="project-list">
          <div class="project-item">
            <h3>Project One</h3>
            <p>Description of project one.</p>
          </div>
          <div class="project-item">
            <h3>Project Two</h3>
            <p>Description of project two.</p>
          </div>
          <div class="project-item">
            <h3>Project Three</h3>
            <p>Description of project three.</p>
          </div>
        </div>
      </div>
    </section>
  </main>
  <!-- Footer -->
  <footer>
    <div class="container">
      <p>&copy; 2025 Your Name. All rights reserved.</p>
    </div>
  </footer>
  <!-- JavaScript for Auto-Hiding Header -->
  <script>
    let lastScrollTop = 0;
    const header = document.getElementById("header");
    window.addEventListener("scroll", () => {
      let scrollTop = window.pageYOffset || document.documentElement.scrollTop;
      if (scrollTop > lastScrollTop) {
          header.classList.add("hidden");
      } else {
          header.classList.remove("hidden");
      }
      lastScrollTop = scrollTop;
    });
  </script>
</body>
</html>""",
    "resources.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Your Name - Resources</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- Auto-Hiding Header -->
  <header id="header">
    <div class="container">
      <nav>
        <ul>
          <li><a href="about.html">About Me</a></li>
          <li><a href="projects.html">Projects</a></li>
          <li><a href="resources.html" class="active">Resources</a></li>
          <li><a href="contact.html">Contact Me</a></li>
        </ul>
      </nav>
    </div>
  </header>
  <!-- Resources Section -->
  <main>
    <section id="resources">
      <div class="container">
        <h1>Resources</h1>
        <p>Download my resume and connect with me on LinkedIn:</p>
        <a href="resume.pdf" class="btn" target="_blank">Download Resume</a>
        <a href="https://linkedin.com/in/yourprofile" class="btn" target="_blank">LinkedIn Profile</a>
      </div>
    </section>
  </main>
  <!-- Footer -->
  <footer>
    <div class="container">
      <p>&copy; 2025 Your Name. All rights reserved.</p>
    </div>
  </footer>
  <!-- JavaScript for Auto-Hiding Header -->
  <script>
    let lastScrollTop = 0;
    const header = document.getElementById("header");
    window.addEventListener("scroll", () => {
      let scrollTop = window.pageYOffset || document.documentElement.scrollTop;
      if (scrollTop > lastScrollTop) {
          header.classList.add("hidden");
      } else {
          header.classList.remove("hidden");
      }
      lastScrollTop = scrollTop;
    });
  </script>
</body>
</html>""",
    "contact.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Your Name - Contact Me</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- Auto-Hiding Header -->
  <header id="header">
    <div class="container">
      <nav>
        <ul>
          <li><a href="about.html">About Me</a></li>
          <li><a href="projects.html">Projects</a></li>
          <li><a href="resources.html">Resources</a></li>
          <li><a href="contact.html" class="active">Contact Me</a></li>
        </ul>
      </nav>
    </div>
  </header>
  <!-- Contact Section -->
  <main>
    <section id="contact">
      <div class="container">
        <h1>Contact Me</h1>
        <form id="contact-form">
          <label for="name">Name</label>
          <input type="text" id="name" name="name" placeholder="Your name" required>
          <label for="email">Email</label>
          <input type="email" id="email" name="email" placeholder="Your email" required>
          <label for="message">Message</label>
          <textarea id="message" name="message" placeholder="Your message" required></textarea>
          <button type="submit" class="btn">Send Message</button>
        </form>
      </div>
    </section>
  </main>
  <!-- Footer -->
  <footer>
    <div class="container">
      <p>&copy; 2025 Your Name. All rights reserved.</p>
    </div>
  </footer>
  <!-- JavaScript for Auto-Hiding Header -->
  <script>
    let lastScrollTop = 0;
    const header = document.getElementById("header");
    window.addEventListener("scroll", () => {
      let scrollTop = window.pageYOffset || document.documentElement.scrollTop;
      if (scrollTop > lastScrollTop) {
          header.classList.add("hidden");
      } else {
          header.classList.remove("hidden");
      }
      lastScrollTop = scrollTop;
    });
  </script>
</body>
</html>""",
    "style.css": """/* Global Styles */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
body {
  font-family: 'Arial', sans-serif;
  background: #fff;
  color: #333;
  line-height: 1.6;
}
/* Container */
.container {
  width: 90%;
  max-width: 1000px;
  margin: auto;
  padding: 20px;
}
/* Header Styling */
header {
  background: #f8f8f8;
  border-bottom: 2px solid #e67e22;
  position: fixed;
  width: 100%;
  top: 0;
  left: 0;
  z-index: 1000;
  transition: transform 0.3s ease-in-out;
}
header.hidden {
  transform: translateY(-100%);
}
header .container {
  display: flex;
  justify-content: center;
}
header nav ul {
  list-style: none;
  display: flex;
}
header nav ul li {
  margin: 0 15px;
}
header nav ul li a {
  text-decoration: none;
  font-size: 1.1em;
  color: #333;
  font-weight: bold;
  padding: 10px;
  transition: color 0.3s ease;
}
header nav ul li a:hover,
header nav ul li a.active {
  color: #e67e22;
}
/* Main Section */
main {
  padding-top: 100px;
}
section {
  padding: 60px 0;
  text-align: center;
}
section img {
  max-width: 200px;
  border-radius: 50%;
  margin-top: 20px;
}
/* Footer */
footer {
  background: #f8f8f8;
  border-top: 1px solid #ddd;
  padding: 20px 0;
  text-align: center;
  font-size: 0.9em;
}
/* Button Styles */
.btn {
  display: inline-block;
  margin: 10px 5px;
  padding: 10px 20px;
  background: #e67e22;
  color: #fff;
  text-decoration: none;
  border-radius: 4px;
  transition: background 0.3s ease;
}
.btn:hover {
  background: #cf711c;
}
/* Project Items */
.project-list {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  justify-content: center;
}
.project-item {
  background: #f9f9f9;
  padding: 20px;
  width: 300px;
  border-radius: 8px;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
}
/* Contact Form */
form {
  max-width: 500px;
  margin: auto;
  text-align: left;
}
form label {
  margin-top: 10px;
  display: block;
  font-weight: bold;
}
form input, form textarea {
  width: 100%;
  padding: 10px;
  margin-top: 5px;
  border: 1px solid #ccc;
  border-radius: 4px;
}
form textarea {
  min-height: 150px;
  resize: vertical;
}
form button {
  margin-top: 15px;
  padding: 10px 20px;
  width: 100%;
  border: none;
  background: #e67e22;
  color: #fff;
  font-size: 1em;
  border-radius: 4px;
  cursor: pointer;
}
form button:hover {
  background: #cf711c;
}
/* Responsive */
@media (max-width: 600px) {
  header nav ul {
    flex-direction: column;
  }
  header nav ul li {
    margin-bottom: 10px;
  }
}
"""
}

# Write the files into a zip archive
zip_filename = "website.zip"
with zipfile.ZipFile(zip_filename, "w") as zipf:
    for filename, content in files.items():
        zipf.writestr(filename, content)

print(f"Created {zip_filename} containing all website files.")
