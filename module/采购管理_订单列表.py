from module import *


class 采购管理_订单列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchasingCenter/purchasingOrderManagement/purchasingOrderList"

    @property
    def 采购订单列表(self):
        return self.table("采购订单号")

    def 查询订单号(self, 采购申请单号=None, 订单状态="待接收"):
        self.navigate()
        self.page.wait_for_load_state("networkidle")
        self.page.get_by_text(订单状态).click()
        采购订单总数 = self.采购订单列表.table_div.locator("tr").count()
        for i in range(采购订单总数):
            i = i + 1
            self.采购订单列表.get_row_locator(i).click()
            if self.page.get_by_text(采购申请单号).count():
                break
            self.采购订单列表.get_row_locator(i).click()
        引用单号 = self.page.get_by_text(采购申请单号)
        采购订单号 = self.采购订单列表.get_row_locator(引用单号).locator(
            f"xpath=/preceding::tr[position()=1]").first.locator("td").first.text_content()
        return 采购订单号




