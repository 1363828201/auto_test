from module import *
from data_module.采购管理数据类模块 import *


class 采购管理_新增订单_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchasingCenter/purchasingOrderManagement/addPurchasingOrder"

    @property
    def 采购明细表(self):
        return self.table("订单数量")

    def 物料表(self):
        return self.table("库存数")

    def 零备件物料表(self):
        return self.table("零件编码")

    def 新增订单(self, 数量=1, 物料类别="成品采购", 供应商=None, 采购类型="普通采购订单", 对应公司=None):
        self.navigate()
        订单信息 = 采购管理数据类_新建采购单()
        self.快捷操作_填写表单(**订单信息.as_dict(), 物料类别=物料类别, 供应商=供应商, 采购类型=采购类型, 对应公司=对应公司)
        self.page.get_by_text("选择已有明细").click()
        for i in range(数量):
            if 物料类别 == "零备件采购":
                self.零备件物料表().get_cell("", i).click()
            else:
                self.物料表().get_cell("", i).click()
        self.click_button("确定")
        for j in range(数量):
            明细信息 = 采购管理数据类_明细()
            明细信息.后缀 = j + 1
            self.快捷操作_填写表格(self.采购明细表, j, **明细信息.as_dict())
        self.locators().表单项中包含操作元素("自动下发").locator(".ant-checkbox-input").check()
        self.click_button("立即下单")
        self.click_button("确定")
        self.page.wait_for_timeout(2_000)
        self.click_button("确定")
        return 订单信息.采购订单号

    def 新增订单_不自动下发(self, 数量=1, 物料类别="成品采购", 供应商=None, 采购类型="普通采购订单", 对应公司=None):
        self.navigate()
        订单信息 = 采购管理数据类_新建采购单()
        self.快捷操作_填写表单(**订单信息.as_dict(), 物料类别=物料类别, 供应商=供应商, 采购类型=采购类型, 对应公司=对应公司)
        self.page.get_by_text("选择已有明细").click()
        for i in range(数量):
            if 物料类别 == "零备件采购":
                self.零备件物料表().get_cell("", i).click()
            else:
                self.物料表().get_cell("", i).click()
        self.click_button("确定")
        for j in range(数量):
            明细信息 = 采购管理数据类_明细()
            明细信息.后缀 = j + 1
            self.快捷操作_填写表格(self.采购明细表, j, **明细信息.as_dict())
        self.locators().表单项中包含操作元素("自动下发").locator(".ant-checkbox-input").uncheck()
        self.click_button("立即下单")
        self.click_button("确定")
        return 订单信息.采购订单号

    def 新增订单_自动下发_关联仓库(self, 数量=1, 物料类别="成品采购", 供应商=None, 采购类型="普通采购订单", 对应公司=None):
        self.navigate()
        订单信息 = 采购管理数据类_新建采购单()
        self.快捷操作_填写表单(**订单信息.as_dict(), 物料类别=物料类别, 供应商=供应商, 采购类型=采购类型, 对应公司=对应公司)
        self.page.get_by_text("选择已有明细").click()
        for i in range(数量):
            if 物料类别 == "零备件采购":
                self.零备件物料表().get_cell("", i).click()
            else:
                self.物料表().get_cell("", i).click()
        self.click_button("确定")
        for j in range(数量):
            明细信息 = 采购管理数据类_明细()
            明细信息.后缀 = j + 1
            self.快捷操作_填写表格(self.采购明细表, j, **明细信息.as_dict())
        self.page.get_by_text("需要关联仓库。", exact=True).click()
        self.locators().表单项中包含操作元素("自动下发").locator(".ant-checkbox-input").uncheck()
        self.click_button("立即下单")
        self.click_button("确定")
        return 订单信息.采购订单号



