/**
 * Actions API Client
 *
 * Generated at: 2026-01-09 00:25:02
 * SDK Version: 0.12.0
 * App Name: code_review
 * App Version: 0.1.0
 * Author: RIGOL Technology
 *
 * This file is auto-generated. Do not edit manually.
 */

import { RestAPIClient } from '@rigol/uv-api'


/**
 * 连接仪器请求.
 */
export interface ConnectRequest {
  instrument_type?: any
  visa_address?: any
  channel?: any
}

/**
 * 连接仪器响应.
 */
export interface ConnectResponse {
  success?: any
  instrument_type?: any
  message: any
  idn: any
}

/**
 * action 示例入参（覆盖多类型）.
 */
export interface DemoActionPayload {
  number: any
  text: any
  numbers: any
  mapping: any
  when?: any
  payload_bytes?: any
}

/**
 * action 示例返回（回显+摘要）.
 */
export interface DemoActionResult {
  echo?: any
  payload_bytes_len: any
  payload_preview_hex: any
  note: any
}

/**
 * pyvisa_uv 最简 SCPI 查询入参.
 */
export interface DemoScpiQueryRequest {
  visa_address?: any
  command: any
  timeout_ms: any
}

/**
 * pyvisa_uv 最简 SCPI 查询结果.
 */
export interface DemoScpiQueryResult {
  ok?: any
  visa_address?: any
  command?: any
  result: any
  error: any
}

/**
 * 读取 FlatnessRun 的响应模型.
 */
export interface FlatnessRunRead {
  id?: any
  created_at?: any
  start_frequency?: any
  stop_frequency?: any
  scan_points?: any
  dut_visa_address?: any
  rsa_visa_address?: any
  dg_visa_address?: any
  dut_flatness?: any
  rsa_flatness?: any
  points_json?: any
  note?: any
}

/**
 * 启动测试请求.
 */
export interface StartTestRequest {
  start_frequency?: any
  stop_frequency?: any
  scan_points?: any
}

/**
 * 停止测试响应.
 */
export interface StopTestResponse {
  success?: any
  message: any
}

/**
 * 测试结果.
 */
export interface TestResult {
  data_points?: any
  dut_max_power?: any
  dut_min_power?: any
  dut_flatness?: any
  rsa_max_power?: any
  rsa_min_power?: any
  rsa_flatness?: any
}

/**
 * 测试状态响应.
 */
export interface TestStatusResponse {
  progress?: any
  result?: any
}

/**
 * API Client
 *
 * Auto-generated from backend actions
 */
export class Client extends RestAPIClient {
  constructor() {
    super()
  }

  /**
   * get app info
   */
  async get_app_config() {
    return await this.action<any>('get_app_config')
  }

  /**
   * get app action details
   */
  async get_all_action_details() {
    return await this.action<any>('get_all_action_details')
  }

  /**
   * get all attribute groups
   */
  async get_all_attribute_groups() {
    return await this.action<any>('get_all_attribute_groups')
  }

  /**
   * trigger once attributes snapshot push for a group
   */
  async trig_attributes_snapshot(group_name: string) {
    return await this.action<boolean>('trig_attributes_snapshot', { group_name })
  }

  /**
   * get attribute value by path
   */
  async get_attribute(attribute_path: string) {
    return await this.action<any>('get_attribute', { attribute_path })
  }

  /**
   * set attribute value by path
   */
  async set_attribute(attribute_path: string, value: any) {
    return await this.action<boolean>('set_attribute', { attribute_path, value })
  }

  /**
   * [Demo] action 多类型参数回显/校验示例
   */
  async demo_action_echo(payload: DemoActionPayload) {
    return await this.action<DemoActionResult>('demo_action_echo', { payload })
  }

  /**
   * [Demo] attributes 启动模拟任务（状态/进度推送）
   */
  async demo_task_start(total_steps: number, interval_s: number) {
    return await this.action<boolean>('demo_task_start', { total_steps, interval_s })
  }

  /**
   * [Demo] attributes 停止模拟任务
   */
  async demo_task_stop() {
    return await this.action<boolean>('demo_task_stop')
  }

  /**
   * [Demo] attributes 重置模拟任务状态
   */
  async demo_task_reset() {
    return await this.action<boolean>('demo_task_reset')
  }

  /**
   * [Demo] notice 发送一条带按钮的通知
   */
  async demo_notice_send(title: string, content: string) {
    return await this.action<boolean>('demo_notice_send', { title, content })
  }

  /**
   * [Demo] notice 按钮回调处理
   */
  async demo_notice_ack(action: string) {
    return await this.action<Record<string, any>>('demo_notice_ack', { action })
  }

  /**
   * [Demo] logging 输出一串 info/error 日志
   */
  async demo_logging_emit(lines: number) {
    return await this.action<boolean>('demo_logging_emit', { lines })
  }

  /**
   * [Demo] pyvisa_uv SCPI 查询（query）
   */
  async demo_scpi_query(request: DemoScpiQueryRequest) {
    return await this.action<DemoScpiQueryResult>('demo_scpi_query', { request }, {
      headers: { 'X-UV-Action-Timeout': '20000' },
    })
  }

  /**
   * [Demo] pyvisa_uv SCPI 写入（write）
   */
  async demo_scpi_write(visa_address: string, command: string, timeout_ms: number) {
    return await this.action<boolean>('demo_scpi_write', { visa_address, command, timeout_ms }, {
      headers: { 'X-UV-Action-Timeout': '20000' },
    })
  }

  /**
   * 获取可用的VISA资源列表
   */
  async list_visa_resources() {
    return await this.action<string[]>('list_visa_resources', undefined, {
      headers: { 'X-UV-Action-Timeout': '20000' },
    })
  }

  /**
   * 连接仪器
   */
  async connect_instrument(request: ConnectRequest) {
    return await this.action<ConnectResponse>('connect_instrument', { request }, {
      headers: { 'X-UV-Action-Timeout': '30000' },
    })
  }

  /**
   * 断开仪器连接
   */
  async disconnect_instrument(instrument_type: any) {
    return await this.action<ConnectResponse>('disconnect_instrument', { instrument_type })
  }

  /**
   * 断开所有仪器
   */
  async disconnect_all_instruments() {
    return await this.action<StopTestResponse>('disconnect_all_instruments')
  }

  /**
   * 启动平坦度测试
   */
  async start_flatness_test(request: StartTestRequest) {
    return await this.action<StopTestResponse>('start_flatness_test', { request })
  }

  /**
   * 停止平坦度测试
   */
  async stop_flatness_test() {
    return await this.action<StopTestResponse>('stop_flatness_test')
  }

  /**
   * 获取测试状态
   */
  async get_test_status() {
    return await this.action<TestStatusResponse>('get_test_status')
  }

  /**
   * 获取测试结果
   */
  async get_test_result() {
    return await this.action<TestResult>('get_test_result')
  }

  /**
   * 清空测试数据
   */
  async clear_test_data() {
    return await this.action<StopTestResponse>('clear_test_data')
  }

  /**
   * [Flatness] 保存当前测试结果到数据库
   */
  async save_flatness_run(note: string) {
    return await this.action<number>('save_flatness_run', { note })
  }

  /**
   * [Flatness] 查询历史测试记录（最近 N 条）
   */
  async list_flatness_runs(limit: number) {
    return await this.action<FlatnessRunRead[]>('list_flatness_runs', { limit })
  }

  /**
   * [Flatness] 获取一条历史记录详情（含 points_json）
   */
  async get_flatness_run(run_id: number) {
    return await this.action<FlatnessRunRead>('get_flatness_run', { run_id })
  }

}