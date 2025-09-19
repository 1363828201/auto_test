from module import *


class Locators:
    def __init__(self, page: Page):
        self.page = page

    def button_按钮(self, text, nth=-1, timeout=30_000) -> Locator:
        button = self.page.locator("button")
        for word in text:
            button = button.filter(has_text=word)
        button.click(timeout=timeout)
        return button.locator('visible=true').nth(nth)

    def below_元素下方紧邻的元素(self, 要找的元素类型="*") -> Locator:
        return self.page.locator(f"xpath=/following::{要找的元素类型}[position()=1]")

    def 表单项中包含操作元素(self, 字段名: Locator | str) -> Locator:
        if isinstance(字段名, str):
            操作元素locator = self.page.locator(
                ".u-mb-10, .head.u-mb-12, .u-fs-14, label, .required-grid, .ant-radio-group, .ant-modal-header, .bold.u-mb-12, .title, .item, .u-mr-20, .gap-2, .widht220, .text-right, .ant-row-flex, .required-field").locator(
                "visible=true").filter(
                has=self.page.get_by_text(字段名))
            return 操作元素locator
        else:
            return 字段名

    def 表单项中包含操作元素的最上级div(self, 字段名: Locator | str) -> Locator:
        """
        工艺订单信息页面 = ".u-mb-10"--h4
        工艺设置工艺流程/添加产品明细 = ".head.u-mb-12"
        工艺设置 = ".ant-radio-group"
        工艺综合检实际检验数量 = ".u-mr-20"--span
        工艺综合检综合判定数量 = ".gap-2"--span
        工艺综合检合格数量 = ".widht220"--span
        采购审批流程页面 = ".ant-modal-header"
        采购订单流程设置页面 = ".bold.u-mb-12"
        采购计划页面 = "label"
        采购新增页面 = ".text-right" --span
        销售发货流程设置页面 = ".bold.u-mb-12"--span
        销售发货流程设置页面 = ".title"
        销售发货页面 = ".item"
        外协品检页面 = ".text-right"
        采购品检结果页面 = ".ant-row-flex"
        采购品检结果页面 = ".required-field"
        采购新增采购页面申请单号 = ".c-card.u-mb-12"
        同级工艺 = ".c-relation-checkboxgroup"
        """
        if isinstance(字段名, str):
            最终上级元素locator = self.page.locator(
                ".u-mb-10, .head.u-mb-12, .u-fs-14, label, .required-grid, .ant-radio-group, .ant-modal-header, .bold.u-mb-12, .title, .item, .u-mr-20, .gap-2, .widht220, .text-right, .ant-row-flex, .required-field, .c-relation-title").locator(
                "visible=true").filter(
                has=self.page.get_by_text(字段名)).locator(self.below_元素下方紧邻的元素())
            return 最终上级元素locator
        else:
            return 字段名

