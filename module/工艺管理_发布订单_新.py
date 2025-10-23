from module import *
from data_module.工艺管理数据类模块 import *


class 工艺管理_发布订单_新_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processManagement/orderManagement/IssueOrder"


    @property
    def 明细表(self):
        return self.table("物料编码")

    @property
    def 备料数据(self):
        return self.table("长")

    @property
    def 工艺数据(self):
        return self.table("计划工时")

    def 发布订单(self, 明细数量=1, 工艺流程: dict = None, 外协加工方: dict = None, 内部加工方="技术部", 同级工艺: dict = None):
        currentUrl = self.page.url
        if self.url not in currentUrl:
            self.navigate()
            订单信息 = 工艺管理数据类_订单信息()
            self.快捷操作_填写表单(**订单信息.as_dict())
            self.快捷操作_填写表单(工艺流程)
            if 同级工艺:
                self.page.locator(".c-technology-add").last.click()
                self.快捷操作_填写表单(同级工艺)
            for i in range(明细数量):
                self.click_button("添加明细")
                self.明细表.get_cell("", i).click()
                新增明细 = 工艺管理数据类_新建工艺单明细()
                新增明细.后缀 = i + 1
                self.快捷操作_填写表格(self.明细表, i, **新增明细.as_dict())
            self.click_button("添加至工艺订单")
            self.page.wait_for_timeout(2_000)
            红点总数 = self.page.locator(".ant-badge-dot").count()
            备料总数 = self.page.locator(".ant-badge").get_by_text("备料").count()
            if 红点总数:
                for 明细数量i in range(明细数量):
                    明细里面红点数 = self.page.locator(".edit-box").nth(明细数量i).locator(".ant-badge-dot").count()
                    工艺类型 = self.page.locator(".edit-box").nth(明细数量i).locator(
                        ".ant-badge-dot").first.locator("xpath=../..").text_content()
                    红点中外部工艺总数 = self.page.locator(".edit-box").nth(明细数量i).locator(
                        ".ant-badge-dot").first.locator("xpath=../..").get_by_text(" 外 ").count()
                    # if 工艺类型 == " 备料 ":
                    #     添加备料明细 = 工艺管理数据类_新建备料明细_新()
                    #     添加备料明细.后缀 = 明细数量i + 1
                    #     self.快捷操作_填写表格(self.table("长", 明细数量i), 0, **添加备料明细.as_dict())
                    if 明细里面红点数:
                        for 明细里面红点数i in range(明细里面红点数):
                            有红点工艺 = self.page.locator(".edit-box").nth(明细数量i).locator(".ant-badge-dot").first.locator("xpath=..")
                            self.click_button(有红点工艺)

                            if " 外 " in 工艺类型:
                                选择外协加工方下拉框 = self.page.get_by_text("请选择供应方").last
                                self.click_button(选择外协加工方下拉框)
                                for 红点中外部工艺总数i in range(红点中外部工艺总数):
                                    选择外协加工方 = self.page.get_by_text(外协加工方[f"外协加工方{红点中外部工艺总数i+1}"]).last
                                    self.click_button(选择外协加工方)
                            else:
                                # 计划工时 = self.page.get_by_placeholder("工时").last
                                # 计划工时.fill("100.56")
                                # 计划工艺交期 = self.page.get_by_placeholder("请选择时间").last
                                选择内部加工方下拉框 = self.page.get_by_text("请选择加工方").last
                                self.click_button(选择内部加工方下拉框)
                                选择内部加工方 = self.page.get_by_text(内部加工方).last
                                self.click_button(选择内部加工方)
                                self.page.keyboard.press("Escape")
                    else:
                        break
                self.click_button("立即发布")
                if 备料总数:
                    self.click_button("取消")
            else:
                self.click_button("立即发布")
                if 备料总数:
                    self.click_button("取消")
            assert self.locators().表单项中包含操作元素的最上级div("工艺订单编号").text_content() == 订单信息.订单单号
            return 订单信息.订单单号
        else:
            self.快捷操作_填写表单(工艺流程)
            if 同级工艺:
                self.page.locator(".c-technology-add").last.click()
                self.快捷操作_填写表单(同级工艺)
            for i in range(明细数量):
                self.click_button("添加明细")
                self.明细表.get_cell("", i).click()
                新增明细 = 工艺管理数据类_新建工艺单明细()
                新增明细.后缀 = i + 1
                self.快捷操作_填写表格(self.明细表, i, **新增明细.as_dict())
            self.click_button("添加至工艺订单")
            红点总数 = self.page.locator(".ant-badge-dot").count()
            备料总数 = self.page.locator(".ant-badge").get_by_text("备料").count()
            if 红点总数:
                for 明细数量i in range(明细数量):
                    明细里面红点数 = self.page.locator(".edit-box").nth(明细数量i).locator(".ant-badge-dot").count()
                    if 明细里面红点数:
                        for 明细里面红点数i in range(明细里面红点数):
                            self.page.locator(".edit-box").nth(明细数量i).locator(".ant-badge-dot").first.click()
                            self.page.wait_for_timeout(2_000)
                            工艺类型 = self.page.locator(".edit-box").nth(明细数量i).locator(".ant-badge-dot").first.locator("xpath=../..").text_content()
                            if 工艺类型 == "备料":
                                添加备料明细 = 工艺管理数据类_新建备料明细()
                                添加备料明细.后缀 = 明细数量i + 1
                                self.快捷操作_填写表格(self.table("料号", 0), 0, **添加备料明细.as_dict())
                            elif " 外 " in 工艺类型:
                                self.page.get_by_text("请选择供应方").last.click()
                                self.page.wait_for_timeout(2_000)
                                self.page.get_by_text(外协加工方[f"外协加工方{明细里面红点数i+1}"]).last.click()
                            else:
                                # 计划工时 = self.page.get_by_placeholder("工时").last
                                # 计划工时.fill("100.56")
                                # 计划工艺交期 = self.page.get_by_placeholder("请选择时间").last
                                self.page.get_by_text("请选择加工方").last.click()
                                self.page.wait_for_timeout(2_000)
                                self.page.get_by_text(内部加工方).last.click()
                                self.page.keyboard.press("Escape")
                    else:
                        break
                self.click_button("立即发布")
                if 备料总数:
                    self.click_button("取消")
            else:
                self.click_button("立即发布")

    def 导入明细发布(self):
        self.navigate()
        订单信息 = 工艺管理数据类_订单信息()
        self.快捷操作_填写表单(**订单信息.as_dict())
        self.click_button("导入明细")
        with self.page.expect_file_chooser() as chooser:
            self.click_button("选择文件")
            self.page.wait_for_timeout(5_000)
        chooser.value.set_files("C:/Users/Administrator/Desktop/测试文件/工艺订单产品信息导入模版(工艺)多300个.xls")
        self.click_button("开始上传")
        self.page.wait_for_selector(".anticon-loading", state="hidden", timeout=100000)
        expect(self.page.get_by_text("上传成功").last).to_be_visible()
        self.click_button("知道了")
        self.click_button("立即发布")
        self.page.wait_for_selector(".anticon-loading", state="hidden", timeout=100000)
        return 订单信息.订单单号










