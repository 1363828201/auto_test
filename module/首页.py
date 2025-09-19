from module import *
from module.BasePage import PageObject


class 外协测试A_首页_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/home?menuType=0&memberId=1478662015252692993&userKey=7BA1494591C5C3209A3EC4FE3412636EDC2E04C35C701CAC1301E97F516A988F3AB7B07CF2D1C0893FC8A95BC67BEC33D0890166B1E66465F74A17EC404DA6EE17E8243222C9E4661B3DB26FFD3F0D280B919C405612B80D33719EEA9A403A4D7E501337C9E9089AE5693B54A9F2CD13"
        # self.url = "/home"
        self.外协测试A = self.page.get_by_title("外协测试A")
        self.undefined = self.page.get_by_title("undefined")
        self.登录过期 = self.page.get_by_text("登录过期, 即将跳转到登录页面!")


class 中模网_首页_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/home?menuType=0&memberId=126636&userKey=7BA1494591C5C3209A3EC4FE3412636EDC2E04C35C701CAC1301E97F516A988F3AB7B07CF2D1C0892957EBF95CFA2F49045187B648481BF0C100C3645664C6917CE7437386A0C80C6F555EE48D4EDE48EDB7F26867C415743D9195AAC3236FCD"
        # self.url = "/home"
        self.中国模具网先生 = self.page.locator(".user-panel").get_by_title("中国模具网先生")
        self.undefined = self.page.get_by_title("undefined")
        self.登录过期 = self.page.get_by_text("登录过期, 即将跳转到登录页面!")


class 外协测试B_首页_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/home?menuType=0&memberId=1478662354118901761&userKey=7BA1494591C5C3209A3EC4FE3412636EDC2E04C35C701CAC1301E97F516A988F3AB7B07CF2D1C0893FC8A95BC67BEC33467F4356AF979BF2F3DF53C07905E761802ED3936ECF0D751ABD4461FF1E93110015E9337885FA9F0D02AE34CC8231E000472102FB453A632C4DA3EC2589B82D"
        # self.url = "/home"
        self.外协测试B = self.page.get_by_title("外协测试B")
        self.undefined = self.page.get_by_title("undefined")
        self.登录过期 = self.page.get_by_text("登录过期, 即将跳转到登录页面!")


class Chloe_首页_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        # 测试环境Chloe登录地址
        self.url = "/home?menuType=0&memberId=1777525817560006656&userKey=7BA1494591C5C3209A3EC4FE3412636EDC2E04C35C701CAC1301E97F516A988F3AB7B07CF2D1C089BCDBCD8EFDA18D5F60CCF30143333CB407CB8AD7B18617E276F11712759F2E5735E9444C4DB4F59B463CD9FCCBB537CC7B4ABCF86ED592263C17DC30B6278D3691B215EF733FA265"
        # 线上Chloe登录地址
        # self.url = "/home?menuType=0&memberId=1777503971838406656&userKey=7BA1494591C5C3209A3EC4FE3412636EDC2E04C35C701CAC1301E97F516A988F3AB7B07CF2D1C08920235C36E904E694B12211BA5178C271A117A20C1498A04BE843A31DBE2304A79A2F1905998335B20EFEA66408AAE96FFC8893A4D10C683835A95E064CC416E59AD73FE7C5C7FB85"
        # self.url = "/home"
        self.Chloe = self.page.get_by_title("克洛伊")
        self.undefined = self.page.get_by_title("undefined")
        self.登录过期 = self.page.get_by_text("登录过期, 即将跳转到登录页面!")

