import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="module")
def driver():
    # Setup Chrome
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

def test_guvi_menu_xpath(driver):
    driver.get("https://www.guvi.in")
    time.sleep(3)

    #Parent_Locator_for_selected_elements=//a[text()='Courses']/parent::*)[2]
    parent_course=driver.find_element(By.XPATH, "(//a[text()='Courses']/parent::*)[2]")
    print("\nParent Element of 'Courses':", parent_course.tag_name)

    #first child element of each parent
    first_child = driver.find_element(By.XPATH, "//a[text()='Courses']/parent::*/*[1]")
    print("First child: ",first_child.tag_name)

    #finding second sibling
    second_sibling = driver.find_element(By.XPATH, "//a[text()='Courses']/following-sibling::*[2]")
    print("Second Sibling: ", second_sibling.tag_name)

    #finding parent element of an element with attribute href
    parent_of_href = driver.find_element(By.XPATH, "//*[@href]/parent::*")
    print("Parent of element with attribute href: ", parent_of_href.tag_name)

    #finding anchester of element
    anchestors = driver.find_elements(By.XPATH, "//a[text()='Courses']/ancestor::*")
    print("Ancestors of 'Courses': ",[anchestor.tag_name for anchestor in anchestors])

    # All following siblings of Courses
    following_siblings = driver.find_elements(By.XPATH, "//a[text()='Courses']/following-sibling::*")
    print("Following Sibling: ", [fs.text for fs in following_siblings if fs.text.strip() != ""])

    # All preceding elements of Courses
    preceding_elements = driver.find_elements(By.XPATH, "//a[text()='Courses']/preceding::*")
    print("Number of preceding elements: ", len(preceding_elements))
