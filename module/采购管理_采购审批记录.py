from module import *


class 采购管理_采购审批记录_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchaseManage/purchaseApprovalRecod"

    @property
    def 采购审批列表(self):
        return self.table("采购申请单号")

    def 已完成列表(self, 采购申请单号):
        self.navigate()
        self.page.get_by_text("已完成").click()
        expect(self.page.get_by_text(采购申请单号)).to_be_visible()
        return 采购申请单号





