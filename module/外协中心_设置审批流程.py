from module import *


class 外协中心_设置审批流程_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/outSourcingManagement/setting/outsourcingApprovalSet"

    def OA审批流程(self):
        self.navigate()
        self.表单_radio选择(self.page.locator(".ant-radio-group"), "OA审批流程")
        self.click_button("保存")

    def 不走审批流程(self):
        self.navigate()
        self.表单_radio选择(self.page.locator(".ant-radio-group"), "不走审批流程")
        self.click_button("保存")





