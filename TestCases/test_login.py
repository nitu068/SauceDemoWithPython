from Utilities.readProperties import ReadConfig
from Utilities.customLogger import LogGen
from PageObjects.LoginPage import LoginPage
class Test_TC001_LoginTest:
    baseUrl=ReadConfig.getApplicationUrl()
    logger=LogGen.loggen()
    def test_title_verify(self,setup):
        self.driver=setup
        self.driver.get(self.baseUrl)
        self.logger.info("*******Title verification started ********")
        if self.driver.title=="Swag Labs":
            assert True
            self.logger.info("*******Title verification finished ********")
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\Screenshots\\" + "test_title_verify.png")
            self.driver.close()
            assert False
    def test_login(self,setup):
        self.driver=setup
        self.driver.get(self.baseUrl)
        self.lp=LoginPage(self.driver)
        self.logger.info("*******login started ********")
        self.lp.setUsername(ReadConfig.getUserName())
        self.lp.setPassword(ReadConfig.getPassword())
        self.lp.clickLogin()
        if self.lp.getAppLogoName()=="Swag Labs":
            assert True
            self.logger.info("*******Login finished ********")
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\Screenshots\\" + "test_login.png")
            self.driver.close()
            assert False


