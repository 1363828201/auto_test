import datetime
from module import *



class 销售管理_待发货列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/supplyChain/salesCenter/salesDeliveryManagement/deliveryDetail"

    @property
    def 主表格(self):
        return self.table("销售单号")

    @property
    def 发货表(self):
        return self.table("本次发货数量")

    def 发货(self, 采购订单号=None, 物料类型="零备件"):
        self.navigate()
        self.page.get_by_text(物料类型, exact=True).click()
        if not 采购订单号:
            if "销售单号" in self.主表格.get_header_list():
                采购订单号 = self.主表格.get_cell("销售单号", 0).text_content()
            elif "供应链销售单号" in self.主表格.get_header_list():
                采购订单号 = self.主表格.get_cell("供应链销售单号", 0).text_content()
        行号 = self.主表格.get_row_locator(采购订单号).first.get_attribute("rowid")
        self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text("发货").click()
        发货单号 = f"auto发货单_{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        self.page.get_by_text("发货单号").locator("input").fill(发货单号)
        本次发货数量 = self.发货表.get_cell("待发货数量", 采购订单号).text_content()
        self.page.locator(".ant-input").last.fill(本次发货数量)
        self.表单_checkbox选择("提交发货单", "本次发货无需关联仓库")
        self.click_button("确定")
        return 发货单号

    def 部分发货(self, 采购订单号=None, 物料类型="零备件"):
        self.navigate()
        self.page.get_by_text(物料类型, exact=True).click()
        if not 采购订单号:
            if "销售单号" in self.主表格.get_header_list():
                采购订单号 = self.主表格.get_cell("销售单号", 0).text_content()
            elif "供应链销售单号" in self.主表格.get_header_list():
                采购订单号 = self.主表格.get_cell("供应链销售单号", 0).text_content()
        行号 = self.主表格.get_row_locator(采购订单号).first.get_attribute("rowid")
        self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').get_by_text("发货").click()
        发货单号 = f"auto发货单_{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        self.page.get_by_text("发货单号").locator("input").fill(发货单号)
        self.page.locator(".ant-input").last.fill("1")
        self.表单_checkbox选择("提交发货单", "本次发货无需关联仓库")
        self.click_button("确定")
        return 发货单号

    def 批量发货(self, 采购订单号=None, 物料类型="零备件"):
        self.navigate()
        self.page.get_by_text(物料类型, exact=True).click()
        self.page.wait_for_timeout(2_000)
        if not 采购订单号:
            if "销售单号" in self.主表格.get_header_list():
                采购订单号 = self.主表格.get_cell("销售单号", 0).text_content()
            elif "供应链销售单号" in self.主表格.get_header_list():
                采购订单号 = self.主表格.get_cell("供应链销售单号", 0).text_content()
        for i in range(self.主表格.get_row_locator(采购订单号).count()):
            行号 = self.主表格.get_row_locator(采购订单号).nth(i).get_attribute("rowid")
            self.page.locator(".vxe-table--fixed-left-wrapper").locator(f'//tr[@rowid="{行号}"]').locator(
                ".vxe-cell--checkbox").click()
        self.click_button("批量发货")
        发货单号 = f"auto发货单_{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        self.page.locator(".u-mr-16").locator("input").fill(发货单号)
        for i in range(self.发货表.get_row_locator(采购订单号).count()):
            本次发货数量 = self.发货表.get_cell("待发货数量", i).text_content()
            行号 = self.发货表.get_row_locator(采购订单号).nth(i).get_attribute("rowid")
            self.page.locator(".vxe-table--fixed-right-wrapper").locator(f'//tr[@rowid="{行号}"]').locator(
                ".ant-input").fill(本次发货数量)
        self.表单_checkbox选择("提交发货单", "本次发货无需关联仓库")
        self.click_button("确定")
        return 发货单号






