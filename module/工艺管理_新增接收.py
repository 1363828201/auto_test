from module import *
import pyperclip

class 工艺管理_新增接收_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processExecution/receiveManage/AddNewReceive"

    @property
    def 主表格(self):
        return self.table("移交单号")

    def 接收(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单单号/名称", 0).text_content()
        for i in range(self.主表格.get_row_locator(订单单号).count()):
            行号 = self.主表格.get_row_locator(订单单号).nth(i).get_attribute("rowid")
            self.page.locator(".vxe-table--fixed-left-wrapper").locator(f'//tr[@rowid="{行号}"]').locator(".vxe-cell--checkbox").click()
        self.click_button("提交")
        return 订单单号

    def 扫码接收(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单单号/名称", 0).text_content()
        物料编码 = self.主表格.get_cell("物料编码", 订单单号).text_content()
        二维码 = f"WL-{订单单号}<#seq#>{物料编码}"
        pyperclip.copy(二维码)
        self.click_button(self.page.get_by_text("扫码接收"))
        self.page.keyboard.press('Control+V')
        self.page.keyboard.press("Enter")
        self.page.wait_for_timeout(2_000)
        expect(self.page.get_by_text("成功")).to_be_visible()
        return 订单单号

    def 搜索接收(self, 订单单号=None):
        self.navigate()
        if not 订单单号:
            订单单号 = self.主表格.get_cell("订单单号/名称", 0).locator("span").text_content()
        self.快捷操作_填写表单(订单单号=订单单号)
        self.click_button("搜索")
        self.page.get_by_text("200 条/页").click()
        self.page.get_by_text("300 条/页").click()
        self.page.locator(".vxe-table--fixed-wrapper").get_by_title("全选/取消").click()
        self.click_button("提交")
        self.page.wait_for_selector(".ant-spin-spinning", state="hidden", timeout=500000)
        return 订单单号





