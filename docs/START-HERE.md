# Run Panther Parking on Mac
Install Python 3.12 or newer and open Terminal in the extracted project directory (the directory containing requirements.txt).

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app init-db
python -m flask --app app run --debug
```

Visit http://127.0.0.1:5000. No NBR installer or XAMPP is needed. Register a driver and a separate admin account, using passwords of at least eight characters. Stop the server with Control-C, then run:

```sh
python -m flask --app app make-admin admin@pvamu.edu
python -m pytest -v
python -m flask --app app run --debug
```
Use the actual email you registered for the admin. Do not reinitialize the database after registering; init-db deletes existing data. This is a local classroom demo, not a production deployment.

## Demo
1. Log in as a driver, view lots, register Honda Civic, black, plate PV123.
2. Try registering PV123 again to demonstrate duplicate validation.
3. Apply for a Student permit; show pending status.
4. Log out and log in as admin. Add a lot named Demo Lot, zone Student, capacity 50; edit capacity to 60.
5. Open Approve permits and approve the application.
6. Log back in as the driver and show approved status.
7. Explain how the route reads input, service checks rules and repository uses parameterized SQL.

## Submission and limitations
Use the professor's template-created team repository. Add actual team names, create issues from acceptance-criteria.md, review changes with teammates and follow the provided Git guide. Do not claim historical tests-first commits or reviews that did not happen. Suggested AI disclosure: ChatGPT generated implementation drafts, acceptance criteria, tests and setup notes; team members must review, run and understand them. The original eight tests were retained and 19 new tests authored. Python syntax compilation was performed; pytest could not execute in the generation environment because Flask is unavailable and package installation failed. Verify all tests locally before releasing. Week 3 change request not supplied; implement it and complete change-request.md before submission. The original deadline has passed; ask the instructor about late submission and tagging rather than misrepresenting dates.
