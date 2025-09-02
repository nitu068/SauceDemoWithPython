
class LoginPage:
    def __init__(self,driver):
        self.driver=driver
    textbox_username_xpath="//input[@id='user-name']"
    textbox_password_xpath="//input[@id='password']"
    btn_login_xpath="//input[@id='login-button']"
    logo_name_xpath="//div[@class='app_logo']"
    def setUsername(self, username):
        self.driver.find_element("xpath", self.textbox_username_xpath).clear()
        self.driver.find_element("xpath", self.textbox_username_xpath).send_keys(username)
    def setPassword(self,password):
        self.driver.find_element("xpath",self.textbox_password_xpath).clear()
        self.driver.find_element("xpath",self.textbox_password_xpath).send_keys(password)
    def clickLogin(self):
        self.driver.find_element("xpath",self.btn_login_xpath).click()
    def getAppLogoName(self):
        logoName=self.driver.find_element("xpath",self.logo_name_xpath).text
        return logoName
        '''if logoName=="Swag Labs":
            return True
        else:
            return False'''