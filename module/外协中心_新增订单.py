from module import *
from data_module.外协中心数据类模块 import *

class 外协中心_新增订单_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/outSourcingManagement/orderManagement/newProcessOutSourcingOrder"

    @property
    def 明细表(self):
        return self.table("物料编码")


    @property
    def 工艺数据(self):
        return self.table("计划工时")

    def 发布订单(self, 明细数量=1, 工艺流程: dict = None, 外协加工方: dict = None, 同级工艺: dict = None):
        currentUrl = self.page.url
        if self.url not in currentUrl:
            self.navigate()
            外协单号 = f"auto外协单_{datetime.datetime.now().strftime("%y%m%d%H%M%S")}"
            self.page.get_by_placeholder("最多输入30字符").fill(外协单号)
            self.快捷操作_填写表单(工艺流程)
            if 同级工艺:
                self.page.locator(".c-technology-add").last.click()
                self.快捷操作_填写表单(同级工艺)
            for i in range(明细数量):
                self.click_button("添加明细")
                self.明细表.get_cell("", i).click()
                新增明细 = 外协中心数据类_新建外协单明细()
                新增明细.后缀 = i + 1
                self.快捷操作_填写表格(self.明细表, i, **新增明细.as_dict())
            self.click_button("添加至工艺订单")
            红点总数 = self.page.locator(".ant-badge-dot").count()
            if 红点总数:
                for 明细数量i in range(明细数量):
                    明细里面红点数 = self.page.locator(".edit-box").nth(明细数量i).locator(".ant-badge-dot").count()
                    if 明细里面红点数:
                        for 明细里面红点数i in range(明细里面红点数):
                            self.page.locator(".edit-box").nth(明细数量i).locator(".ant-badge-dot").first.click()
                            self.page.wait_for_timeout(2_000)
                            self.page.get_by_text("请选择供应方").last.click()
                            self.page.wait_for_timeout(2_000)
                            self.page.get_by_text(外协加工方[f"外协加工方{明细里面红点数i+1}"]).last.click()
                            self.page.keyboard.press("Escape")
                    else:
                        break
            self.click_button("立即发布")
            expect(self.page.get_by_text("成功")).to_be_visible()
            return 外协单号
        else:
            self.快捷操作_填写表单(工艺流程)
            if 同级工艺:
                self.page.locator(".c-technology-add").last.click()
                self.快捷操作_填写表单(同级工艺)
            for i in range(明细数量):
                self.click_button("添加明细")
                self.明细表.get_cell("", i).click()
                新增明细 = 外协中心数据类_新建外协单明细()
                新增明细.后缀 = i + 1
                self.快捷操作_填写表格(self.明细表, i, **新增明细.as_dict())
            self.click_button("添加至工艺订单")
            红点总数 = self.page.locator(".ant-badge-dot").count()
            if 红点总数:
                for 明细数量i in range(明细数量):
                    明细里面红点数 = self.page.locator(".edit-box").nth(明细数量i).locator(".ant-badge-dot").count()
                    if 明细里面红点数:
                        for 明细里面红点数i in range(明细里面红点数):
                            self.page.locator(".edit-box").nth(明细数量i).locator(".ant-badge-dot").first.click()
                            self.page.wait_for_timeout(2_000)
                            self.page.get_by_text("请选择供应方").last.click()
                            self.page.wait_for_timeout(2_000)
                            self.page.get_by_text(外协加工方[f"外协加工方{明细里面红点数i+1}"]).last.click()
                            self.page.keyboard.press("Escape")
                    else:
                        break
            self.click_button("立即发布")





