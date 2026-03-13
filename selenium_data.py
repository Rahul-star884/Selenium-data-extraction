from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# open chrome browser
driver = webdriver.Chrome()

# open website
driver.get("https://books.toscrape.com/")

# wait 2 seconds so page loads properly
time.sleep(2)

print("Books from website:\n")

# find all books on page
books = driver.find_elements(By.CLASS_NAME, "product_pod")

# print first 5 books
for i in range(5):
    
    # get book title
    title = books[i].find_element(By.TAG_NAME, "h3").text
    
    # get book price
    price = books[i].find_element(By.CLASS_NAME, "price_color").text
    
    print("Book:", i+1)
    print("Title:", title)
    print("Price:", price)
    print()

# stop program until user presses enter
input("Press Enter to close browser")

# close browser
driver.quit()