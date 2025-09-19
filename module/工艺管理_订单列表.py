from module import *


class 工艺管理_订单列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processManagement/orderManagement/orderList"

    @property
    def 主表格(self):
        return self.table("订单单号")

    def 已完成明细详情(self, 订单单号=None):
        self.navigate()
        self.page.get_by_text("已完成").click()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单单号/名称", 0).text_content()
        self.主表格.get_row_locator(订单单号).click()
        with self.page.expect_popup() as new_page:
            self.主表格.get_row_locator(订单单号).locator(f"xpath=/following::td[position()=1]").locator(
                "tbody").first.click()
        page_new = new_page.value
        self.page = page_new
        assert self.locators().表单项中包含操作元素的最上级div("订单状态").text_content() == "已完成"

    def 删除工艺订单(self, 订单单号):
        while True:
            self.navigate()
            self.search("订单单号", "auto")
            if self.page.get_by_role("tab").get_by_text("待确认(0)").count():
                break
            else:
                self.page.get_by_role("tab").get_by_text("待确认").click()
                self.主表格.get_row_locator(订单单号).first.click()
                with self.page.expect_popup() as new_page:
                    self.主表格.get_row_locator(订单单号).locator(f"xpath=/following::td[position()=1]").locator(
                        "tbody").first.click()
                    self.page.close()
                page_new = new_page.value
                self.page = page_new
                self.click_button("批量操作")
                self.page.get_by_text("批量删除").click()
                self.page.locator(".ant-checkbox").first.click()
                self.click_button("确认")








