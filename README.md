# Web Application Testing with Selenium

Automated web application testing using **Python** and **Selenium WebDriver**.  
This project tests the login (valid and invalid) and logout functionality of the [OrangeHRM demo site](https://opensource-demo.orangehrmlive.com/).



## Table of Contents
- [About](#about)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [Usage](#usage)
- [Test Cases Covered](#test-cases-covered)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)



## About
This project demonstrates automated functional testing of a web application using Selenium.  
It covers the following functionalities:

1. Logging in with valid credentials.
2. Logging in with invalid credentials.
3. Logging out after a successful login.

Test results are logged in a local file `test_results.log`.



## Technologies Used
- **Python** – Programming language for test scripts.
- **Selenium** – For browser automation.
- **ChromeDriver** – WebDriver for Google Chrome.



## Project Structure
web-app-testing-selenium/
│
├── test_script.py # Main Selenium test script
├── test_results.log # Log file generated after running tests
└── README.md # Project documentation



## Setup & Installation
1. **Clone the repository**
```bash
git clone https://github.com/jayen120/web-app-testing-selenium.git
cd web-app-testing-selenium

2. Install dependencies
    pip install selenium

3. Download ChromeDriver
* Ensure ChromeDriver is installed and added to your system PATH.
* Download link: https://sites.google.com/chromium.org/driver/



## Usage
1. Run the Python script to execute all tests:
    python test_script.py

2. Test results will be saved in:
    test_results.log



## Test Cases Covered
1. Valid Login
* Checks that logging in with correct credentials redirects to the dashboard.
* ✅ Logs “Test Passed” if successful, ❌ “Test Failed” otherwise.

2. Invalid Login
* Checks that logging in with wrong credentials shows an error message.
* ✅ Logs “Test Passed” if error appears, ❌ “Test Failed” otherwise.

3. Logout
* Checks that the logout button redirects back to the login page.
* ✅ Logs “Test Passed” if logout successful, ❌ “Test Failed” otherwise.



## Contributing
Contributions are welcome! Steps:
1. Fork the repository.

2. Create a new branch:
    git checkout -b feature/your-feature

3. Commit your changes:
    git commit -m "Add some feature"

4. Push to your branch:
    git push origin feature/your-feature

5. Open a pull request.



## License
This project is licensed under the MIT License – see the LICENSE file for details.



## Contact
Your Name – jayadev0101@gmail.com
GitHub: https://github.com/jayen120



If you want, I can also **make a super-succinct, visually appealing version** with badges for Python, Selenium, and GitHub that looks professional right on top of GitHub. It will really make your repo pop.  

Do you want me to make that version too?