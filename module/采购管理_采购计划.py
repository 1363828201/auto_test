from module import *
from data_module.采购管理数据类模块 import *


class 采购管理_采购计划_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/purchaseManage/purchaseManage/applyPurchasePlanList"
        self.申请单号 = self.page.get_by_text("申请单号").locator(f"xpath=/following::input[position()=1]")
        self.采购内容 = self.page.get_by_text("采购内容").locator(f"xpath=/following::input[position()=1]")

    @property
    def 物料表(self):
        return self.table("库存数")

    @property
    def 采购明细表(self):
        return self.table("订单数量")
    @property
    def 采购计划表(self):
        return self.table("采购申请单号")

    @property
    def 审批明细表(self):
        return self.table("物料编码")

    def 新增采购(self, 数量=1, 订单数量=None, 交货日期=None):
        self.navigate()
        self.click_button("新增采购")
        申请单号 = f"auto申请单_{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        采购内容 = f"auto采购内容_{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
        self.page.wait_for_timeout(2_000)
        self.申请单号.fill(申请单号)
        self.采购内容.fill(采购内容)
        self.click_button("添加已有明细")
        for i in range(数量):
            self.物料表.get_cell("", i).click()
            self.click_button("确定")
            明细信息 = 采购管理数据类_明细()
            self.快捷操作_填写表格(self.采购明细表, i, **明细信息.as_dict(), 订单数量=订单数量, 交货日期一键设置=交货日期)
        self.click_button("提交")
        return 申请单号

    def 提交审批(self, 关联单据=None, 采购类型="普通采购订单", 物料类别=None, 对应公司=None, 选择供应商="外协测试A", 单价=None, 优惠金额=None, 计划交货日期=None):
        self.navigate()
        if 关联单据:
            采购申请单号 = self.采购计划表.get_cell("采购申请单号", 关联单据).text_content()
        else:
            采购申请单号 = self.采购计划表.get_cell("采购申请单号", 0).text_content()
        self.采购计划表.get_row_locator(采购申请单号).get_by_text("提交审批").click()
        明细数 = self.审批明细表.table_body_tr.count()
        采购计划信息 = 采购管理数据类_新建采购计划单()
        self.快捷操作_填写表单(**采购计划信息.as_dict(), 采购类型=采购类型, 对应公司=对应公司)
        if self.page.get_by_text("采购来源：工艺清单"):
            for i in range(明细数):
                采购明细信息 = 采购管理数据类_提交审批表格填写()
                采购明细信息.后缀 = i + 1
                self.快捷操作_填写表格(self.审批明细表, i, **采购明细信息.as_dict(), 物料类别=物料类别, 选择供应商=选择供应商, 单价=单价, 优惠金额=优惠金额, 计划交货日期=计划交货日期)
        else:
            for i in range(明细数):
                采购明细信息 = 采购管理数据类_提交审批表格填写()
                采购明细信息.后缀 = i + 1
                self.快捷操作_填写表格(self.审批明细表, i, **采购明细信息.as_dict(), 选择供应商=选择供应商, 单价=单价, 优惠金额=优惠金额)
        self.locators().表单项中包含操作元素("审批完成后自动转成采购订单").locator(".ant-checkbox-input").check()
        self.locators().表单项中包含操作元素("自动下发").locator(".ant-checkbox-input").check()
        self.click_button("确定")
        self.page.wait_for_timeout(2_000)
        self.click_button("确定")
        expect(self.page.get_by_text("成功!")).to_be_visible()
        return 采购申请单号





