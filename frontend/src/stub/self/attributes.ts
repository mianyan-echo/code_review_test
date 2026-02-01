/**
 * Attributes Store
 *
 * Generated at: 2026-01-09 00:25:02
 * SDK Version: 0.12.0
 * App Name: code_review
 * App Version: 0.1.0
 * Author: RIGOL Technology
 *
 * This file is auto-generated. Do not edit manually.
 */

import { storeManager, useAttributeMonitor } from '@rigol/uv-api'


export interface FlatnessTestAttributes {
  dut_connected: boolean
  dut_visa_address: string
  rsa_connected: boolean
  rsa_visa_address: string
  dg_connected: boolean
  dg_visa_address: string
  test_status: string
  current_point: number
  total_points: number
  current_frequency: number
  progress_percent: number
  status_message: string
  frequencies: any[]
  dut_powers: any[]
  rsa_powers: any[]
  dut_flatness: number
  rsa_flatness: number
}

/**
 * Create or get FlatnessTestAttributes store
 *
 * @param appId - Application ID
 * @param initialState - Optional initial state
 * @returns Store manager instance
 */
export const useFlatnessTest = (appId?: string, initialState?: FlatnessTestAttributes) => {
  const store = storeManager.register<FlatnessTestAttributes>(
    'FlatnessTestAttributes',
    initialState || {
      dut_connected: false,
      dut_visa_address: '',
      rsa_connected: false,
      rsa_visa_address: '',
      dg_connected: false,
      dg_visa_address: '',
      test_status: 'idle',
      current_point: 0,
      total_points: 0,
      current_frequency: 0.0,
      progress_percent: 0.0,
      status_message: '',
      frequencies: [],
      dut_powers: [],
      rsa_powers: [],
      dut_flatness: 0.0,
      rsa_flatness: 0.0,
    },
    {}
  )

  useAttributeMonitor({
    appId: appId,
    store: store,
  })
  return store
}

export interface DemoTaskAttributes {
  status: string
  progress_percent: number
  current_step: number
  total_steps: number
  message: string
  steps: any[]
}

/**
 * Create or get DemoTaskAttributes store
 *
 * @param appId - Application ID
 * @param initialState - Optional initial state
 * @returns Store manager instance
 */
export const useDemoTask = (appId?: string, initialState?: DemoTaskAttributes) => {
  const store = storeManager.register<DemoTaskAttributes>(
    'DemoTaskAttributes',
    initialState || {
      status: 'idle',
      progress_percent: 0.0,
      current_step: 0,
      total_steps: 0,
      message: '',
      steps: [],
    },
    {}
  )

  useAttributeMonitor({
    appId: appId,
    store: store,
  })
  return store
}
