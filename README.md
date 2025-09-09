# Conduit - QA Automation

I selected this project because it provides a comprehensive set of real-world test scenarios that closely mirror those encountered
in day-to-day QA projects. It includes all the critical components typically required by clients—such as authentication, CRUD
operations, and user interaction flows. Additionally, the project offers multiple frontend and backend implementations, each with
its own GitHub repository, making the architecture modular and interchangeable. This variety ensures a broader testing scope and
allows for demonstrating both frontend and backend testing strategies.

I used "https://github.com/Sean-Miningah/realWorld-DjangoRestFramework" for backend
and "https://github.com/khaledosman/react-redux-realworld-example-app" for frontend

I made all the effort to run these two together but as I'm not a full web developer I couldn't fully integrate both frontend and
backend, and finally made all the test using the "conduit" demo version at "https://conduit-realworld-example-app.fly.dev/"

## Tools & Frameworks
- Python 3.x
- Selenium
- Pytest
- Pytest-HTML

## Setup Instructions
1. Create and activate a virtual environment:
   	```bash
   	python -m venv venv
   	venv\Scripts\activate

2. Install dependencies:
	pip install -r requirements.txt

3. Run tests
	pytest --html=reports/report.html --self-contained-html
