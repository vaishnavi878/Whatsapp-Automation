import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service

# -------------------------
# Step 1: Load contacts from CSV
# -------------------------
contacts_df = pd.read_csv(r"C:\Users\vaishnavi\OneDrive\Desktop\WA\contacts.csv")
print("Contacts loaded:")
print(contacts_df)

# -------------------------
# Step 2: Setup ChromeDriver
# -------------------------
driver_path = r"C:\Users\vaishnavi\OneDrive\Desktop\WA\chromedriver-win64\chromedriver.exe"
service = Service(driver_path)
driver = webdriver.Chrome(service=service)

# Open WhatsApp Web
driver.get("https://web.whatsapp.com/")
print("Scan the QR code with your phone and press Enter in the console...")
input()  # Wait for you to scan

# -------------------------
# Step 3: Function to send message
# -------------------------
def send_whatsapp_message(contact_name, message):
    try:
        # Search for the contact
        search_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
        search_box.clear()
        time.sleep(1)
        search_box.send_keys(contact_name)
        search_box.send_keys(Keys.ENTER)
        time.sleep(2)

        # Type and send the message
        message_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
        message_box.send_keys(message)
        message_box.send_keys(Keys.ENTER)
        print(f"✅ Message sent to {contact_name}")
        time.sleep(1)
    except Exception as e:
        print(f"❌ Failed to send message to {contact_name}: {e}")

# -------------------------
# Step 4: Loop through all contacts and send messages
# -------------------------
for index, row in contacts_df.iterrows():
    send_whatsapp_message(row['Name'], row['Message'])

# -------------------------
# Step 5: Close browser after all messages
# -------------------------
time.sleep(5)
driver.quit()
print("All messages sent and browser closed!")
