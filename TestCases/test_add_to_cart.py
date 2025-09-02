import time
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.support.wait import WebDriverWait

from Utilities.readProperties import ReadConfig
from Utilities.customLogger import LogGen
from PageObjects.LoginPage import LoginPage
from PageObjects.InventryPage import Inventry
class Test_TC002_AddToCart:
    baseUrl = ReadConfig.getApplicationUrl()
    logger = LogGen.loggen()

    def test_add_to_cart(self, setup):
        self.driver = setup
        self.driver.get(self.baseUrl)
        self.lp = LoginPage(self.driver)
        self.logger.info("*******login started ********")
        self.lp.setUsername(ReadConfig.getUserName())
        self.lp.setPassword(ReadConfig.getPassword())
        self.lp.clickLogin()
        if self.lp.getAppLogoName() == "Swag Labs":
            self.addToCart=Inventry(self.driver)
            self.addToCart.addBackPack()
            time.sleep(2)
            self.addToCart.addBikeLight()
            time.sleep(2)
            self.addToCart.clickCart()
            time.sleep(2)
            print("title: "+self.addToCart.getCartTitle())
            if self.addToCart.getCartTitle()=="Your Cart":
                self.addToCart.clickCheckout()
                time.sleep(2)
                if self.addToCart.getCheckoutTitle()=="Checkout: Your Information":
                    self.addToCart.setCheckoutDetails("Tushar","Singh","560092")
                    time.sleep(2)
                    self.addToCart.clickContinue()
                    if self.addToCart.getCheckoutOverviewTitle()=="Checkout: Overview":
                        time.sleep(2)
                        self.addToCart.clickFinish()
                        if self.addToCart.getThanksMsg()=="Thank you for your order!":
                            time.sleep(2)
                            assert True
                            self.logger.info("*******shopping finished ********")
                            self.driver.close()
                        else:
                            self.addToCart.testFailed(".\\Screenshots\\" + "test_add_to_cart.png")
                            assert False
                    else:
                        self.addToCart.testFailed(".\\Screenshots\\" + "test_add_to_cart.png")
                        assert False
                else:
                    self.addToCart.testFailed(".\\Screenshots\\" + "test_add_to_cart.png")
                    assert False
            else:
                self.addToCart.testFailed(".\\Screenshots\\" + "test_add_to_cart.png")
                assert False
        else:
            self.addToCart.testFailed(".\\Screenshots\\" + "test_add_to_cart.png")
            assert False