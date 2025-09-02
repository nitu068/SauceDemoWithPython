import configparser
config=configparser.RawConfigParser()
config.read(".\\Configurations\\config.ini")

class ReadConfig:
    @staticmethod
    def getApplicationUrl():
        url=config.get('settings','appUrl')
        return url

    @staticmethod
    def getUserName():
        email = config.get('settings', 'userName')
        return email

    @staticmethod
    def getPassword():
        password = config.get('settings', 'password')
        return password