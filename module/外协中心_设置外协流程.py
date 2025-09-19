from module import *


class 外协中心_设置外协流程_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/outSourcingManagement/supplierManagement/mySupplier"


    @property
    def 主表格(self):
        return self.table("供应商名称")

    def 接收出货收货(self, 供应商名称="外协测试A"):
        self.navigate()
        self.主表格.get_row_locator(供应商名称).get_by_text("修改条款").click()
        self.快捷操作_填写表单(流程配置="接收出货收货")
        self.click_button("确定")

    def 仅接收(self, 供应商名称="外协测试A"):
        self.navigate()
        self.主表格.get_row_locator(供应商名称).get_by_text("修改条款").click()
        self.快捷操作_填写表单(流程配置="仅接收")
        self.click_button("确定")

    def 接收出货(self, 供应商名称="外协测试A"):
        self.navigate()
        self.主表格.get_row_locator(供应商名称).get_by_text("修改条款").click()
        self.快捷操作_填写表单(流程配置="接收出货")
        self.click_button("确定")

    def 接收收货(self, 供应商名称="外协测试A"):
        self.navigate()
        self.主表格.get_row_locator(供应商名称).get_by_text("修改条款").click()
        self.快捷操作_填写表单(流程配置="接收收货")
        self.click_button("确定")





