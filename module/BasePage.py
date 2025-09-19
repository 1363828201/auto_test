from module import *
from module.table import Table
from module.locators import Locators
from utils.my_date import *
from conftest import *
import time
import random
import math


class PageObject:
    def __init__(self, page: Page):
        self.page = page
        self.url = ""

    def navigate(self):
        self.page.goto(self.url)

    @staticmethod
    def 高亮(高亮元素):
        enable = False  #False True
        if enable:
            高亮 = 高亮元素.evaluate("""el => {
                    el.style.animation = 'highlight 1s forwards';
                    const style = document.createElement('style');
                    style.textContent = `
                        @keyframes highlight {
                            0% { border: 2px solid red; }
                            99% { border: 2px solid red; }
                            100% { border: none; }
                        }
                    `;
                    document.head.appendChild(style);
                }""")
            return 高亮

    def center_element(self, element):
        """将元素滚动到屏幕中心"""
        element.wait_for(state="visible")
        element.evaluate("""
            elem => elem.scrollIntoView({
                behavior: "smooth",
                block: "center",
                inline: "center"
            })
        """)
        return element

    def dynamic_focus(self, element, focus_radius=300, duration=2):
        """
        动态聚焦元素及周边区域到屏幕中心
        :param focus_radius: 聚焦区域半径（像素）
        :param duration: 动画时长（秒）
        """
        element.wait_for(state="visible")

        # 获取元素中心坐标
        box = element.bounding_box()
        elem_center_x = box["x"] + box["width"] / 2
        elem_center_y = box["y"] + box["height"] / 2

        # 计算目标偏移量（将元素区域移至屏幕中心）
        viewport = self.page.viewport_size
        target_offset_x = viewport["width"] / 2 - elem_center_x
        target_offset_y = viewport["height"] / 2 - elem_center_y

        # 创建动态聚焦容器
        self.page.add_style_tag(content=f"""
            .dynamic-focus-container {{
                position: fixed;
                top: 0;
                left: 0;
                width: 100vw;
                height: 100vh;
                overflow: hidden;
                z-index: 9998;
                pointer-events: none;
            }}
            .dynamic-focus-mask {{
                position: absolute;
                width: {focus_radius * 2}px;
                height: {focus_radius * 2}px;
                border-radius: 20px;
                box-shadow: 0 0 50px rgba(0,0,0,0.5);
                transition: all {duration}s cubic-bezier(0.25, 0.46, 0.45, 0.94);
            }}
        """)

        # 添加动态聚焦元素
        self.page.evaluate("""([elemX, elemY, radius]) => {
            const container = document.createElement('div');
            container.className = 'dynamic-focus-container';

            const mask = document.createElement('div');
            mask.className = 'dynamic-focus-mask';
            mask.style.left = `${elemX - radius}px`;
            mask.style.top = `${elemY - radius}px`;
            mask.style.width = `${radius*2}px`;
            mask.style.height = `${radius*2}px`;

            container.appendChild(mask);
            document.body.appendChild(container);

            // 保存引用
            window.__focusElements = { container, mask };
        }""", [elem_center_x, elem_center_y, focus_radius])

        # 执行动态移动动画
        self.page.evaluate("""([offsetX, offsetY, radius, duration]) => {
            const { mask } = window.__focusElements;
            const translateX = `calc(50vw - ${offsetX}px - ${radius}px)`;
            const translateY = `calc(50vh - ${offsetY}px - ${radius}px)`;

            mask.style.transform = `translate(${translateX}, ${translateY}) scale(1.2)`;
            mask.style.width = `${radius*2}px`;
            mask.style.height = `${radius*2}px`;
        }""", [target_offset_x, target_offset_y, focus_radius, duration])

        time.sleep(duration)
        return element

    def smooth_mouse_move(self, element, move_duration=1.5):
        """拟真级鼠标移动轨迹"""
        # 获取目标坐标
        box = element.bounding_box()
        target_x = box["x"] + box["width"] / 2
        target_y = box["y"] + box["height"] / 2

        # 生成随机起始点（屏幕边缘）
        viewport = self.page.viewport_size
        start_x = random.choice([0, viewport["width"]])
        start_y = random.uniform(0, viewport["height"]) if start_x in [0, viewport["width"]] else random.choice(
            [0, viewport["height"]])

        # 生成贝塞尔曲线路径
        control_points = [random.uniform(start_x, target_x),random.uniform(start_y, target_y)]

        # 分步移动（60fps）
        steps = int(move_duration * 60)
        for t in [i / steps for i in range(steps + 1)]:
        # 贝塞尔曲线计算
            x = (1 - t) ** 2 * start_x + 2 * (1 - t) * t * control_points[0] + t ** 2 * target_x
            y = (1 - t) ** 2 * start_y + 2 * (1 - t) * t * control_points[1] + t ** 2 * target_y

            self.page.mouse.move(x, y)
        time.sleep(move_duration / steps)

        # 最终悬停微调
        element.hover()
        self.page.mouse.move(target_x + random.uniform(-5, 5), target_y + random.uniform(-5, 5))

    def locators(self):
        return Locators(self.page)

    def table(self, 唯一文字, 表格序号=0):
        return Table(self.page, 唯一文字, 表格序号)

    def click_button(self, button_name: Locator | str, timeout=30_000):
        if isinstance(button_name, str):
            button_loc = self.page.locator("button")
            for 单字符 in button_name:
                button_loc = button_loc.filter(has_text=单字符)
            button_loc = button_loc.locator("visible=true").first
            self.高亮(button_loc)
            # # 1. 元素居中 + 高亮
            # element = self.center_element(button_loc)
            # element.evaluate("elem => elem.style.boxShadow = '0 0 20px rgba(255,0,0,0.5)'")
            # # ========== 第一阶段：动态聚焦元素区域 ==========
            # target_element = self.dynamic_focus(
            #     element=button_loc,
            #     focus_radius=500,  # 聚焦区域半径
            #     duration=5  # 动画时长
            # )
            #
            # # ========== 第二阶段：拟真鼠标操作 ==========
            # self.smooth_mouse_move(
            #     target_element,
            #     move_duration=2  # 移动耗时
            # )
            #
            # # 高亮点击效果
            # target_element.evaluate("""elem => {
            #         elem.style.transition = 'transform 0.3s';
            #         elem.style.transform = 'scale(1.1)';
            #     }""")
            # time.sleep(0.3)
            # self.page.wait_for_timeout(5_000)
            button_loc.click(timeout=timeout)
        else:
            self.高亮(button_name)
            button_name.click()

    def search(self, 搜索项: str, 搜索内容: str):
        self.locators().表单项中包含操作元素的最上级div(搜索项).locator("input").fill(搜索内容)
        self.click_button("搜索")
        self.page.wait_for_load_state("networkidle")

    def hover_retry(self, hover对象: Locator, 下一步点击对象: Locator, 第一步动作="hover", 第二步动作="click", timeout=30_000):
        start_time = time.time()
        while True:
            if time.time() - start_time > timeout / 1000:
                pytest.fail(f"hover重试{hover对象.__str__()}在{timeout/1000}秒内未成功")
            try:
                self.page.mouse.move(x=1, y=1)
                self.page.wait_for_timeout(1_000)
                if 第一步动作 == "hover":
                    hover对象.last.hover()
                else:
                    hover对象.last.click()
                self.page.wait_for_timeout(3_000)
                if 第二步动作 == "click":
                    下一步点击对象.last.click(timeout=3000)
                else:
                    下一步点击对象.last.wait_for(state="visible", timeout=3000)
                break
            except:
                continue

    def 表单_文本框填写(self, 表单项名称: Locator | str, 需要填写的文本: str, 表单最上层定位: Locator = None, timeout: float = None):
        if isinstance(表单项名称, str):
            if 表单最上层定位:
                表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称)).fill(需要填写的文本, timeout=timeout)
            elif self.locators().表单项中包含操作元素的最上级div(表单项名称).locator("input,textarea").locator("visible=true").count():
                self.locators().表单项中包含操作元素的最上级div(表单项名称).locator("input,textarea").locator(
                    "visible=true").last.fill(需要填写的文本, timeout=timeout)
            else:
                self.locators().表单项中包含操作元素的最上级div(表单项名称).last.fill(需要填写的文本, timeout=timeout)
        else:
            self.locators().表单项中包含操作元素的最上级div(表单项名称).locator(".ant-input, .ant-input-number-input").fill(需要填写的文本, timeout=timeout)

    def 表单_下拉框选择(self, 表单项名称: Locator | str, 需要选择的项: str, 表单最上层定位: Locator = None, timeout: float = None):
        if isinstance(表单项名称, str):
            if 表单最上层定位:
                表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称)).locator("visible=true").click(timeout=timeout)
                if 表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称)).locator("visible=true").count():
                    表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称)).locator("visible=true").fill(需要选择的项, timeout=timeout)
                self.page.locator(".ant-select-dropdown").locator("visible=true").get_by_text(需要选择的项, exact=True).click(timeout=timeout)
            else:
                self.locators().表单项中包含操作元素的最上级div(表单项名称).locator("visible=true").click(timeout=timeout)
                # if self.locators.表单项中包含操作元素的最上级div(表单项名称).locator("visible=true").count():
                #     # self.locators.表单项中包含操作元素的最上级div(表单项名称).locator("visible=true").fill(需要选择的项, timeout=timeout)
                self.page.get_by_text(需要选择的项, exact=True).last.click(timeout=timeout)
            # expect(self.page.locator(".combobox")).to_be_hidden(timeout=timeout)
        else:
            self.locators().表单项中包含操作元素的最上级div(表单项名称).locator("visible=true").click(timeout=timeout)
            # if self.locators.表单项中包含操作元素的最上级div(表单项名称).locator("visible=true").count():
            #     # self.locators.表单项中包含操作元素的最上级div(表单项名称).locator("visible=true").fill(需要选择的项, timeout=timeout)
            self.page.get_by_text(需要选择的项, exact=True).last.click(timeout=timeout)
        # expect(self.page.locator(".combobox")).to_be_hidden(timeout=timeout)

    def 表单_checkbox选择(self, 表单项名称: Locator | str, 需要选择的项: str, 表单最上层定位: Locator = None, timeout: float = None):
        if isinstance(表单项名称, str):
            if 表单最上层定位:
                表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称)).locator("label").locator("visible=true").filter(has_text=需要选择的项).locator("input").check(timeout=timeout)
            else:
                self.locators().表单项中包含操作元素的最上级div(表单项名称).locator("label").locator("visible=true").filter(has_text=需要选择的项).locator("input").check(timeout=timeout)
        else:
            self.locators().表单项中包含操作元素的最上级div(表单项名称).locator("label").locator("visible=true").filter(
                has_text=需要选择的项).locator("input").check(timeout=timeout)

    def 表单_radio选择(self, 表单项名称: Locator | str, 需要选择的项: str, 表单最上层定位: Locator = None, timeout: float = None):
        if isinstance(表单项名称, str):
            if 表单最上层定位:
                表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称)).locator("label").locator("visible=true").filter(has_text=需要选择的项).locator("input").check(timeout=timeout)
            else:
                self.locators().表单项中包含操作元素的最上级div(表单项名称).locator("label, .processContent").locator("visible=true").filter(has_text=需要选择的项).locator("input").check(timeout=timeout)
        else:
            self.locators().表单项中包含操作元素的最上级div(表单项名称).locator("label").locator("visible=true").filter(
                has_text=需要选择的项).first.locator("input").check(timeout=timeout)

    def 表单_switch开关(self, 表单项名称: Locator | str, 开关状态: str, 表单最上层定位: Locator = None, timeout: float = None):
        if isinstance(表单项名称, str):
            if "开" in 开关状态 or "是" in 开关状态:
                开关状态bool = True
            else:
                开关状态bool = False
            if 表单最上层定位:
                表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称)).get_by_role("switch").set_checked(开关状态bool, timeout=timeout)
            else:
                self.locators().表单项中包含操作元素的最上级div(表单项名称).get_by_role("switch").set_checked(开关状态bool, timeout=timeout)
        else:
            if "开" in 开关状态 or "是" in 开关状态:
                开关状态bool = True
            else:
                开关状态bool = False
            if 表单最上层定位:
                表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称)).get_by_role(
                    "switch").set_checked(开关状态bool, timeout=timeout)
            else:
                self.locators().表单项中包含操作元素的最上级div(表单项名称).get_by_role("switch").set_checked(
                    开关状态bool, timeout=timeout)

    def 表单_日期(self, 表单项名称: Locator | str, 日期: str, 表单最上层定位: Locator = None, timeout: float = None):
        if isinstance(表单项名称, str):
            if 表单最上层定位:
                日期控件定位 = 表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称))
            else:
                日期控件定位 = self.locators().表单项中包含操作元素的最上级div(表单项名称)
            日期列表 = 日期.split(",")
            for index, 单日期 in enumerate(日期列表):
                try:
                    int(单日期)
                    格式化后的日期 = 返回当前时间xxxx_xx_xx加N天(int(单日期))
                except:
                    格式化后的日期 = 单日期
                日期控件定位.locator("input").nth(index).click(timeout=timeout)
                日期控件定位.locator("input").nth(index).fill(格式化后的日期, timeout=timeout)
                日期控件定位.locator("input").nth(index).blur(timeout=timeout)
        else:
            if 表单最上层定位:
                日期控件定位 = 表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称))
            else:
                日期控件定位 = self.locators().表单项中包含操作元素的最上级div(表单项名称)
            日期列表 = 日期.split(",")
            for index, 单日期 in enumerate(日期列表):
                try:
                    int(单日期)
                    格式化后的日期 = 返回当前时间xxxx_xx_xx加N天(int(单日期))
                except:
                    格式化后的日期 = 单日期
                日期控件定位.locator("input").nth(index).click(timeout=timeout)
                self.page.locator(".ant-calendar-date-input-wrap").locator(".ant-calendar-input").fill(格式化后的日期, timeout=timeout)
                self.page.keyboard.press('Enter')

    def 表单_设置工艺流程(self, 表单项名称: str, 需要选择的项: str, 表单最上层定位: Locator = None, timeout: float = None):
        if 表单最上层定位:
            表单最上层定位.locator(self.locators().表单项中包含操作元素的最上级div(表单项名称)).locator(".c-technology-num.border-blue").get_by_text(需要选择的项, exact=True).dblclick(timeout=timeout)
        else:
            if "外" in 需要选择的项:
                需要选择的项 = 需要选择的项.replace("外", "")
                self.locators().表单项中包含操作元素的最上级div(表单项名称).locator(".c-technology-num.isForeign").get_by_text(需要选择的项, exact=True).dblclick(timeout=timeout)
            elif "备" in 需要选择的项:
                需要选择的项 = 需要选择的项.replace("备", "")
                self.locators().表单项中包含操作元素的最上级div(表单项名称).locator(".c-technology-num.isInfoType.border-org").get_by_text(需要选择的项, exact=True).dblclick(timeout=timeout)
            else:
                self.locators().表单项中包含操作元素的最上级div(表单项名称).locator(".c-technology-num.border-blue").get_by_text(需要选择的项, exact=True).dblclick(timeout=timeout)

    def 快捷操作_填写表格(self, table: Table, 行定位: int, **填写的字段_值):
        for 表单项, 内容 in 填写的字段_值.items():
            表格cell_td元素 = table.get_cell(表单项, 行定位)
            self.快捷操作_填写表单(default_value={表格cell_td元素: 内容})

    def 快捷操作_填写表单(self, default_value: dict = None, 表单最上层定位: Locator = None, timeout=None, **kwargs):
        if default_value is not None:
            default_value.update(kwargs)
        else:
            default_value = kwargs
        for 表单项, 内容 in default_value.items():
            表单项: Locator | str
            内容: str
            if not 内容:
                continue
            if isinstance(表单项, str):
                if self.locators().表单项中包含操作元素的最上级div(表单项).and_(self.locators().page.locator(".ant-input")).count():
                    self.表单_文本框填写(表单项名称=表单项, 需要填写的文本=内容, 表单最上层定位=表单最上层定位, timeout=timeout)
                elif self.locators().表单项中包含操作元素的最上级div(表单项).locator(".ant-input, .ant-input-number-input").count():
                    self.表单_文本框填写(表单项名称=表单项, 需要填写的文本=内容, 表单最上层定位=表单最上层定位,
                                         timeout=timeout)
                elif self.locators().表单项中包含操作元素的最上级div(表单项).locator(".ant-select-selection").count():
                    self.表单_下拉框选择(表单项名称=表单项, 需要选择的项=内容, 表单最上层定位=表单最上层定位, timeout=timeout)
                elif self.locators().表单项中包含操作元素(表单项).locator(".ant-checkbox").count():
                    self.表单_checkbox选择(表单项名称=表单项, 需要选择的项=内容, 表单最上层定位=表单最上层定位, timeout=timeout)
                elif self.locators().表单项中包含操作元素的最上级div(表单项).locator(".ant-radio-group").count():
                    self.表单_radio选择(表单项名称=表单项, 需要选择的项=内容, 表单最上层定位=表单最上层定位, timeout=timeout)
                elif self.locators().表单项中包含操作元素的最上级div(表单项).get_by_role("switch").count():
                    self.表单_switch开关(表单项名称=表单项, 开关状态=内容, 表单最上层定位=表单最上层定位, timeout=timeout)
                elif self.locators().表单项中包含操作元素的最上级div(表单项).locator(".ant-calendar-picker").count():
                    self.表单_日期(表单项名称=表单项, 日期=内容, 表单最上层定位=表单最上层定位, timeout=timeout)
                elif "设置工艺流程" in 表单项:
                    表单项 = re.sub(r'\d+', '', 表单项)
                    self.表单_设置工艺流程(表单项名称=表单项, 需要选择的项=内容, 表单最上层定位=表单最上层定位, timeout=timeout)
                elif "请选择同级的工艺" in 表单项:
                    表单项 = re.sub(r'\d+', '', 表单项)
                    self.表单_checkbox选择(表单项名称=表单项, 需要选择的项=内容, 表单最上层定位=表单最上层定位, timeout=timeout)
                else:
                    pytest.fail(f"不支持的快捷表单填写:\n{表单项}:{内容}")
            else:
                if self.locators().表单项中包含操作元素的最上级div(表单项).filter(has=self.page.locator(".ant-input, .ant-input-number-input"), has_not=self.page.locator(".ant-calendar-picker-input, .ant-cascader-input")).count():
                    self.表单_文本框填写(表单项名称=表单项, 需要填写的文本=内容, 表单最上层定位=表单最上层定位,
                                         timeout=timeout)
                elif self.locators().表单项中包含操作元素的最上级div(表单项).locator(".ant-select-selection, .ant-cascader-input").count():
                    self.表单_下拉框选择(表单项名称=表单项, 需要选择的项=内容, 表单最上层定位=表单最上层定位,
                                         timeout=timeout)
                elif self.locators().表单项中包含操作元素的最上级div(表单项).locator(".ant-radio-group").count():
                    self.表单_radio选择(表单项名称=表单项, 需要选择的项=内容, 表单最上层定位=表单最上层定位,
                                        timeout=timeout)
                elif self.locators().表单项中包含操作元素的最上级div(表单项).get_by_role("switch").count():
                    self.表单_switch开关(表单项名称=表单项, 开关状态=内容, 表单最上层定位=表单最上层定位,
                                         timeout=timeout)
                elif self.locators().表单项中包含操作元素的最上级div(表单项).locator(".ant-calendar-picker-input").count():
                    self.表单_日期(表单项名称=表单项, 日期=内容, 表单最上层定位=表单最上层定位, timeout=timeout)
                else:
                    pytest.fail(f"不支持的快捷表单填写:\n{表单项}:{内容}")




