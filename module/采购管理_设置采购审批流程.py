from module import *


class 采购管理_设置采购审批流程_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchaseSetting/purchaseApprovalProcess"

    @property
    def 主表格(self):
        return self.table("部门")

    def 无审批(self):
        self.navigate()
        self.主表格.get_row_locator("中国模具网先生").get_by_text("设置流程").click()
        self.表单_radio选择("设置审批流程", "提交需求-下单")
        self.click_button("确定")

    def 无审批确认(self):
        self.navigate()
        self.主表格.get_row_locator("中国模具网先生").get_by_text("设置流程").click()
        self.表单_radio选择("设置审批流程", "提交需求-确认-下单")
        self.click_button("确定")

    def 审批确认(self):
        self.navigate()
        self.主表格.get_row_locator("中国模具网先生").get_by_text("设置流程").click()
        self.表单_radio选择("设置审批流程", "提交需求-确认-审批-下单")
        self.click_button("确定")





