from module import *


class 工艺管理_成本核算_类(PageObject):
    def __init__(self, page):
        super().__init__(page)
        self.url = "/processManagement/workerManagement/ProcessCost"

    @property
    def 主表格(self):
        return self.table("订单单号/名称")

    def 成本核算(self):
        self.navigate()
        self.page.get_by_text("20 条/页").click()
        self.page.get_by_text("100 条/页").click()
        self.click_button("成本核算")
        self.page.wait_for_timeout(2_000)
        明细 = self.page.locator(".vxe-body--expanded-row").count()
        for i in range(明细):
            明细 = 明细
            需输入的工艺数 = self.page.locator(".vxe-body--expanded-row").nth(i).locator(".ant-input").count()
            for j in range(需输入的工艺数):
                if self.page.locator(".vxe-body--expanded-row").nth(i).locator(".ant-input").nth(j).count():
                    self.page.locator(".vxe-body--expanded-row").nth(i).locator(".ant-input").nth(j).fill("100.11")
        else:
            i = i - i
        self.click_button("确定")
        self.click_button("确定")





