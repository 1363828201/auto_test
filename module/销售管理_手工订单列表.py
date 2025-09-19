from module import *
from data_module.销售管理数据类模块 import *


class 销售管理_手工订单列表_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/supplyChain/salesCenter/salesOrderManagement/manualOrderList"

    @property
    def 主表格(self):
        return self.table("供应链销售单号")

    @property
    def 明细表(self):
        return self.table("订单数量")

    def 物料表(self):
        return self.table("库存数")

    def 零备件物料表(self):
        return self.table("零件编码")

    def 新增手工订单(self, 数量=1, 销售类型="成品", 客户名称="金达电子"):
        self.navigate()
        self.click_button("新增手工订单")
        销售单信息 = 销售管理数据类_新建手工销售单()
        self.快捷操作_填写表单(**销售单信息.as_dict(), 销售类型=销售类型, 客户名称=客户名称)
        self.page.get_by_text("选择已有明细").click()
        for i in range(数量):
            if 销售类型 == "零备件":
                self.零备件物料表().get_cell("", i).click()
            else:
                self.物料表().get_cell("", i).click()
        self.click_button("确定")
        for j in range(数量):
            明细信息 = 销售管理数据类_明细()
            明细信息.后缀 = j + 1
            self.快捷操作_填写表格(self.明细表, j, **明细信息.as_dict())
        self.click_button("发布")
        return 销售单信息.销售订单号

    def 转内部订单(self, 销售单号=None):
        self.navigate()
        if not 销售单号:
            销售单号 = self.主表格.get_cell("供应链销售单号", 0).text_content()
        more = self.主表格.get_row_locator(销售单号).locator(".anticon-more")
        转内部订单 = self.page.get_by_text("转内部订单", exact=True)
        self.hover_retry(more, 转内部订单)
        self.click_button("确定")
        self.click_button("发布")
        return 销售单号









