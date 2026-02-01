"""仪器驱动层（组合示例）.

提供 DUT(示波器)、RSA(频谱仪)、DG(信号源) 的 VISA 通信接口。
"""

import math
import time
from typing import List, Optional, Tuple

import pyvisa

from uvapi import UV_LOGGER


class InstrumentDriver:
    """基础VISA仪器驱动类."""

    def __init__(self, visa_address: str = '') -> None:
        self._visa_address = visa_address
        self._resource: Optional[pyvisa.Resource] = None
        self._rm: Optional[pyvisa.ResourceManager] = None

    @property
    def is_connected(self) -> bool:
        return self._resource is not None

    def connect(self, visa_address: str = '') -> Tuple[bool, str]:
        """连接仪器."""
        if visa_address:
            self._visa_address = visa_address

        if not self._visa_address:
            return False, '未指定VISA地址'

        try:
            self._rm = pyvisa.ResourceManager('@uv')
            self._resource = self._rm.open_resource(self._visa_address)
            self._resource.timeout = 10000  # 10秒超时

            # 对于 Socket 连接，需要设置终止符
            if '::SOCKET' in self._visa_address.upper():
                self._resource.read_termination = '\n'
                self._resource.write_termination = '\n'

            idn = self.query('*IDN?')
            if not idn:
                # IDN 查询失败，视为连接失败
                UV_LOGGER.debug('仪器连接失败: IDN查询无响应')
                self._resource.close()
                self._resource = None
                return False, 'IDN查询无响应，请检查仪器连接'
            UV_LOGGER.debug(f'仪器连接成功: {idn}')
            return True, idn
        except Exception as e:
            UV_LOGGER.debug(f'仪器连接失败: {e}')
            self._resource = None
            return False, str(e)

    def disconnect(self) -> bool:
        """断开仪器连接."""
        if self._resource:
            try:
                self._resource.close()
            except Exception as e:
                UV_LOGGER.debug(f'断开连接时出错: {e}')
            finally:
                self._resource = None
        return True

    def write(self, command: str) -> bool:
        """发送命令."""
        if not self._resource:
            UV_LOGGER.debug('仪器未连接')
            return False
        try:
            self._resource.write(command)
            return True
        except Exception as e:
            UV_LOGGER.debug(f'发送命令失败: {command}, 错误: {e}')
            return False

    def query(self, command: str) -> str:
        """查询命令."""
        if not self._resource:
            UV_LOGGER.debug('仪器未连接')
            return ''
        try:
            return self._resource.query(command).strip()
        except Exception as e:
            UV_LOGGER.debug(f'查询命令失败: {command}, 错误: {e}')
            return ''

    def reset(self) -> bool:
        """复位仪器."""
        return self.write('*RST')


class DUTDriver(InstrumentDriver):
    """示波器(DUT)驱动."""

    def __init__(self, visa_address: str = '', channel: str = 'CH1') -> None:
        super().__init__(visa_address)
        self._channel = channel

    def initialize(self) -> bool:
        """初始化示波器配置."""
        commands = [
            '*RST',
            f':CHANnel{self._channel[-1]}:DISPlay ON',
            f':CHANnel{self._channel[-1]}:COUPling DC',
            f':CHANnel{self._channel[-1]}:BWLimit 20M',
            ':ACQuire:TYPE NORMal',
        ]
        for cmd in commands:
            if not self.write(cmd):
                return False
            time.sleep(0.1)
        return True

    def configure_for_frequency(self, frequency: float) -> bool:
        """根据频率配置示波器."""
        # 计算适当的时基: 显示约 10 个周期
        period = 1.0 / frequency
        time_scale = period * 2  # 每格约 2 个周期

        ch_num = self._channel[-1]
        commands = [
            f':TIMebase:MAIN:SCALe {time_scale:.9e}',
            f':CHANnel{ch_num}:SCALe 0.1',  # 100mV/div
        ]
        for cmd in commands:
            if not self.write(cmd):
                return False
            time.sleep(0.05)
        return True

    def read_waveform(self) -> List[float]:
        """读取波形数据."""
        ch_num = self._channel[-1]
        commands = [
            ':STOP',
            f':WAVeform:SOURce CHANnel{ch_num}',
            ':WAVeform:MODE NORMal',
            ':WAVeform:FORMat ASCii',
        ]
        for cmd in commands:
            self.write(cmd)
            time.sleep(0.05)

        # 读取波形数据
        data_str = self.query(':WAVeform:DATA?')
        self.write(':RUN')

        if not data_str:
            return []

        try:
            # 解析ASCII格式的波形数据
            # 移除可能的头部信息 (如 "#9000001234")
            if data_str.startswith('#'):
                header_len = int(data_str[1]) + 2
                data_str = data_str[header_len:]

            values = [float(v) for v in data_str.split(',') if v.strip()]
            return values
        except Exception as e:
            UV_LOGGER.debug(f'解析波形数据失败: {e}')
            return []

    def calculate_power(self, waveform: List[float], impedance: float = 50.0) -> Optional[float]:
        """从波形数据计算功率 (dBm)."""
        if not waveform:
            return None

        try:
            # 计算 RMS 值
            sum_squares = sum(v**2 for v in waveform)
            vrms = math.sqrt(sum_squares / len(waveform))

            # 计算功率: P = Vrms² / R
            power_watts = (vrms**2) / impedance

            # 转换为 dBm: P(dBm) = 10 * log10(P / 1mW)
            if power_watts > 0:
                power_dbm = 10 * math.log10(power_watts / 0.001)
                return round(power_dbm, 2)
            return None
        except Exception as e:
            UV_LOGGER.debug(f'计算功率失败: {e}')
            return None


class RSADriver(InstrumentDriver):
    """频谱分析仪(RSA)驱动."""

    def __init__(self, visa_address: str = '', channel: str = 'CH1') -> None:
        super().__init__(visa_address)
        self._channel = channel

    def initialize(self) -> bool:
        """初始化频谱仪配置."""
        commands = [
            '*RST',
            ':INSTrument:SELect SA',
        ]
        for cmd in commands:
            if not self.write(cmd):
                return False
            time.sleep(0.1)
        return True

    def configure(
        self, center_freq: float, span: float = 1000.0, rbw: float = 1.0, ref_level: float = 0.0
    ) -> bool:
        """配置频谱仪参数."""
        commands = [
            f':SENSe:FREQuency:CENTer {center_freq:.0f}',
            f':SENSe:FREQuency:SPAN {span:.0f}',
            f':DISPlay:WINdow1:TRACe:Y:SCALe:RLEVel {ref_level:.1f}',
            f':SENSe:BANDwidth:RESolution {rbw:.0f}',
            ':INITiate:CONTinuous OFF',
        ]
        for cmd in commands:
            if not self.write(cmd):
                return False
            time.sleep(0.05)
        return True

    def read_peak_power(self) -> Optional[float]:
        """读取频谱峰值功率."""
        # 执行单次扫描
        self.write(':INITiate:CONTinuous OFF')  # 关闭连续扫描，补上漏掉的文档上的scpi
        self.write(':INITiate:IMMediate')
        time.sleep(4)  # 等待扫描完成

        # 开启峰值搜索并读取
        self.write(':CALCulate:MARKer1:MAXimum')
        time.sleep(0.5)

        result = self.query(':CALCulate:MARKer1:Y?')
        if result:
            try:
                return round(float(result), 2)
            except ValueError:
                UV_LOGGER.debug(f'无法解析功率值: {result}')
        return None


class DGDriver(InstrumentDriver):
    """信号发生器(DG)驱动."""

    def __init__(self, visa_address: str = '', channel: str = 'CH1') -> None:
        super().__init__(visa_address)
        self._channel = channel
        self._ch_num = channel[-1] if channel else '1'

    def initialize(self) -> bool:
        """初始化信号发生器配置."""
        commands = [
            '*RST',
            f':SOURce{self._ch_num}:VOLTage:UNIT DBM',
            f':OUTPut{self._ch_num}:IMPedance 50',
        ]
        for cmd in commands:
            if not self.write(cmd):
                return False
            time.sleep(0.1)
        return True

    def set_frequency(self, frequency: float) -> bool:
        """设置输出频率 (Hz)."""
        return self.write(f':SOURce{self._ch_num}:FREQuency {frequency:.0f}')

    def set_power(self, power_dbm: float) -> bool:
        """设置输出功率 (Vpp)."""
        return self.write(f':SOURce{self._ch_num}:VOLTage {power_dbm:.2f}')

    def set_output(self, on: bool) -> bool:
        """开关输出."""
        state = 'ON' if on else 'OFF'
        return self.write(f':OUTPut{self._ch_num}:STATe {state}')

    def configure_output(self, frequency: float, power_dbm: float) -> bool:
        """配置输出参数并开启输出."""
        if not self.set_frequency(frequency):
            return False
        if not self.set_power(power_dbm):
            return False
        return self.set_output(True)

