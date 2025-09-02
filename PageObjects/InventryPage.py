from selenium.webdriver.common.alert import Alert


class Inventry:
    def __init__(self,driver):
        self.driver=driver

    add_sauce_lab_backpack_xpath="//button[@id='add-to-cart-sauce-labs-backpack']"
    add_sauce_lab_bike_light_xpath="//button[@id='add-to-cart-sauce-labs-bike-light']"
    remove_sauce_lab_backpack_xpath="//button[@id='remove-sauce-labs-backpack']"
    remove_sauce_lab_bike_light_xpath="//button[@id='remove-sauce-labs-bike-light']"
    cart_xpath="//a[@class='shopping_cart_link']"
    cart_title_xpath="//span[@class='title']"
    checkout_id="checkout"
    checkout_title_xpath="//span[@class='title']"
    chk_first_name_xpath="//input[@id='first-name']"
    chk_last_name_xpath="//input[@id='last-name']"
    chk_zipcode_xpath="//input[@id='postal-code']"
    chk_continue_btn_xpath="//input[@id='continue']"
    checkout_overview_title_xpath="//span[@class='title']"
    finish_btn_xpath="//button[@id='finish']"
    thanks_msg_xpath="//h2[@class='complete-header']"
    def addBackPack(self):
        self.driver.find_element("xpath",self.add_sauce_lab_backpack_xpath).click()
    def addBikeLight(self):
        self.driver.find_element("xpath",self.add_sauce_lab_bike_light_xpath).click()
    def removeBackPack(self):
        self.driver.find_element("xpath",self.remove_sauce_lab_backpack_xpath).click()
    def removeBikeLight(self):
        self.driver.find_element("xpath",self.remove_sauce_lab_bike_light_xpath).click()
    def clickCart(self):
        self.driver.find_element("xpath",self.cart_xpath).click()
    def clickCheckout(self):
        self.driver.find_element("id",self.checkout_id).click()
    def getCartTitle(self):
        return self.driver.find_element("xpath",self.cart_title_xpath).text
    def getCheckoutTitle(self):
        return self.driver.find_element("xpath",self.checkout_title_xpath).text
    def getCheckoutOverviewTitle(self):
        return self.driver.find_element("xpath",self.checkout_overview_title_xpath).text
    def clickContinue(self):
        self.driver.find_element("xpath",self.chk_continue_btn_xpath).click()

    def clickFinish(self):
       self.driver.find_element("xpath", self.finish_btn_xpath).click()
    def setCheckoutDetails(self,fname,lname,zipcode):
        self.driver.find_element("xpath",self.chk_first_name_xpath).send_keys(fname)
        self.driver.find_element("xpath", self.chk_last_name_xpath).send_keys(lname)
        self.driver.find_element("xpath", self.chk_zipcode_xpath).send_keys(zipcode)
    def getThanksMsg(self):
        return self.driver.find_element("xpath",self.thanks_msg_xpath).text
    def testFailed(self,path):
        self.driver.save_screenshot(path)
        self.driver.close()
