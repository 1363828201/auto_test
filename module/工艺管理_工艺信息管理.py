from module import *


class 工艺管理_工艺信息管理_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processManagement/settings/informationManagement"

    @property
    def 主表格(self):
        return self.table("工艺编号")

    @property
    def 加工部门(self):
        return self.table("设为默认加工部门")

    def 配置加工方(self, 工艺编号=3, 加工部门="技术部"):
        self.navigate()
        行定位 = self.主表格.get_col_list("工艺编号").index(工艺编号)
        部门已存在 = self.主表格.get_cell("加工部门", 行定位).text_content()
        工艺名称 = self.主表格.get_cell("工艺名称", 行定位).text_content()
        if 加工部门 not in 部门已存在:
            self.click_button(self.主表格.get_cell("工艺编号", 行定位).locator("xpath=..").get_by_text("编辑"))
            self.click_button("选择加工部门")
            self.click_button(self.page.get_by_text(加工部门, exact=True))
            self.click_button("完成")
            # self.加工部门.table_div.get_by_text(加工部门).locator("xpath=..").locator("input").first.check()
            self.click_button("确定")
        else:
            self.主表格.get_cell("工艺编号", 行定位).locator("xpath=..").get_by_text("编辑").click()
            if not self.加工部门.table_div.get_by_text(加工部门).locator("xpath=..").locator("input").first.is_checked():
                # self.加工部门.table_div.get_by_text(加工部门).locator("xpath=..").locator("input").first.check()
                self.page.wait_for_timeout(2_000)
                self.click_button("确定")
        return 工艺名称

    def 工艺名称(self, 工艺编号=3):
        self.navigate()
        行定位 = self.主表格.get_col_list("工艺编号").index(工艺编号)
        工艺名称 = self.主表格.get_cell("工艺名称", 行定位).text_content()
        return 工艺名称





