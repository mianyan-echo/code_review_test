<template>
  <div class="flatness-test">
    <!-- 标题栏 -->
    <header class="header">
      <h1 class="title">{{ t('title.appName') }}</h1>
    </header>

    <div class="main-content">
      <!-- 左侧配置面板 -->
      <aside class="config-panel">
        <!-- DUT 配置 -->
        <div class="instrument-card">
          <div class="card-header">
            <span class="card-title">{{ t('instrument.dut') }}</span>
            <span :class="['status-dot', { connected: state.dut_connected }]"></span>
          </div>
          <div class="card-body">
            <div class="form-row">
              <label>{{ t('instrument.visaAddress') }}</label>
              <r-select
                v-model="dutVisaAddress"
                :options="visaOptions"
                :placeholder="t('instrument.selectVisa')"
                filterable
                style="width: 100%"
              />
            </div>
            <div class="form-row">
              <label>{{ t('instrument.channel') }}</label>
              <r-select v-model="dutChannel" :options="channelOptions" style="width: 100%" />
            </div>
            <div class="form-row">
              <r-button
                :theme="state.dut_connected ? 'danger' : 'primary'"
                size="small"
                block
                :loading="connectingStatus.dut"
                @click="toggleDutConnection"
              >
                {{ state.dut_connected ? t('button.disconnect') : t('button.connect') }}
              </r-button>
            </div>
          </div>
        </div>

        <!-- DG 配置 -->
        <div class="instrument-card">
          <div class="card-header">
            <span class="card-title">{{ t('instrument.dg') }}</span>
            <span :class="['status-dot', { connected: state.dg_connected }]"></span>
          </div>
          <div class="card-body">
            <div class="form-row">
              <label>{{ t('instrument.visaAddress') }}</label>
              <r-select
                v-model="dgVisaAddress"
                :options="visaOptions"
                :placeholder="t('instrument.selectVisa')"
                filterable
                style="width: 100%"
              />
            </div>
            <div class="form-row">
              <label>{{ t('instrument.channel') }}</label>
              <r-select v-model="dgChannel" :options="channelOptions" style="width: 100%" />
            </div>
            <div class="form-row">
              <r-button
                :theme="state.dg_connected ? 'danger' : 'primary'"
                size="small"
                block
                :loading="connectingStatus.dg"
                @click="toggleDgConnection"
              >
                {{ state.dg_connected ? t('button.disconnect') : t('button.connect') }}
              </r-button>
            </div>
          </div>
        </div>

        <!-- RSA 配置 -->
        <div class="instrument-card">
          <div class="card-header">
            <span class="card-title">{{ t('instrument.rsa') }}</span>
            <span :class="['status-dot', { connected: state.rsa_connected }]"></span>
          </div>
          <div class="card-body">
            <div class="form-row">
              <label>{{ t('instrument.visaAddress') }}</label>
              <r-select
                v-model="rsaVisaAddress"
                :options="visaOptions"
                :placeholder="t('instrument.selectVisa')"
                filterable
                style="width: 100%"
              />
            </div>
            <div class="form-row">
              <label>{{ t('instrument.channel') }}</label>
              <r-select v-model="rsaChannel" :options="channelOptions" style="width: 100%" />
            </div>
            <div class="form-row">
              <r-button
                :theme="state.rsa_connected ? 'danger' : 'primary'"
                size="small"
                block
                :loading="connectingStatus.rsa"
                @click="toggleRsaConnection"
              >
                {{ state.rsa_connected ? t('button.disconnect') : t('button.connect') }}
              </r-button>
            </div>
          </div>
        </div>

        <!-- 测试参数 -->
        <div class="instrument-card">
          <div class="card-header">
            <span class="card-title">{{ t('test.parameters') }}</span>
          </div>
          <div class="card-body">
            <div class="form-row">
              <label>{{ t('test.startFreq') }}</label>
              <r-input-number
                v-model="startFrequency"
                :min="0.1"
                :max="10000"
                :step="1"
                :suffix="'MHz'"
                style="width: 100%"
              />
            </div>
            <div class="form-row">
              <label>{{ t('test.stopFreq') }}</label>
              <r-input-number
                v-model="stopFrequency"
                :min="0.1"
                :max="10000"
                :step="1"
                :suffix="'MHz'"
                style="width: 100%"
              />
            </div>
            <div class="form-row">
              <label>{{ t('test.scanPoints') }}</label>
              <r-input-number
                v-model="scanPoints"
                :min="2"
                :max="1000"
                :step="10"
                :suffix="t('test.points')"
                style="width: 100%"
              />
            </div>
          </div>
        </div>
      </aside>

      <!-- 右侧图表区域 -->
      <main class="chart-panel">
        <div class="chart-container">
          <div class="chart-header">
            <span class="chart-title">{{ t('chart.title') }}</span>
            <div class="chart-legend">
              <span class="legend-item dut">
                <span class="legend-line"></span>
                {{ t('chart.dutPower') }}
              </span>
              <span class="legend-item rsa">
                <span class="legend-line"></span>
                {{ t('chart.rsaPower') }}
              </span>
            </div>
          </div>
          <v-chart class="chart" :option="chartOption" autoresize />
        </div>

        <!-- 控制栏 -->
        <div class="control-bar">
          <div class="progress-section">
            <r-progress
              :percentage="formattedProgress"
              :status="progressStatus"
              :stroke-width="12"
            />
            <span class="status-text">{{ state.status_message || t('test.idle') }}</span>
          </div>
          <div class="button-section">
            <r-button :loading="isRefreshing" @click="refreshVisaResources">
              {{ t('button.refresh') }}
            </r-button>
            <r-button :disabled="isRunning" @click="clearData">{{ t('button.clear') }}</r-button>
            <r-button v-if="!isRunning" theme="primary" :disabled="!canStart" @click="startTest">
              {{ t('button.start') }}
            </r-button>
            <r-button v-else theme="danger" @click="stopTest">
              {{ t('button.stop') }}
            </r-button>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, getCurrentInstance, onMounted, reactive, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import VChart from 'vue-echarts'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart } from 'echarts/charts'
import {
  TitleComponent,
  TooltipComponent,
  LegendComponent,
  GridComponent
} from 'echarts/components'
import { RButton, RSelect, RInputNumber, RProgress, MessagePlugin } from '@rigol/rdesign'
import { useFlatnessTest } from '@/stub/self/attributes'
import { Client } from '@/stub/self/actions'

// 注册 ECharts 组件
use([CanvasRenderer, LineChart, TitleComponent, TooltipComponent, LegendComponent, GridComponent])

const instance = getCurrentInstance()
const { t } = useI18n()
const store = useFlatnessTest()
const { state } = store
const client = new Client()

// 表单状态
const dutVisaAddress = ref('')
const dutChannel = ref('CH1')
const dgVisaAddress = ref('')
const dgChannel = ref('CH1')
const rsaVisaAddress = ref('')
const rsaChannel = ref('CH1')
const startFrequency = ref(1)
const stopFrequency = ref(200)
const scanPoints = ref(100)
const connectingStatus = reactive({
  dut: false,
  dg: false,
  rsa: false
})

const visaResources = ref<string[]>([])
const isRefreshing = ref(false)

// 计算属性
const visaOptions = computed(() =>
  visaResources.value.map((addr) => ({ label: addr, value: addr }))
)

const channelOptions = [
  { label: 'CH1', value: 'CH1' },
  { label: 'CH2', value: 'CH2' },
  { label: 'CH3', value: 'CH3' },
  { label: 'CH4', value: 'CH4' }
]

const isRunning = computed(() => state.test_status === 'running')

const canStart = computed(
  () => state.dut_connected && state.dg_connected && state.rsa_connected && !isRunning.value
)

const progressStatus = computed(() => {
  if (state.test_status === 'completed') {
    return 'success'
  }
  if (state.test_status === 'error') {
    return 'error'
  }
  return undefined
})

// 格式化进度百分比，保留两位小数
const formattedProgress = computed(() => {
  return Math.round(state.progress_percent * 100) / 100
})

// 图表配置
const chartOption = computed(() => ({
  backgroundColor: 'transparent',
  grid: {
    left: '60',
    right: '30',
    top: '40',
    bottom: '40'
  },
  tooltip: {
    trigger: 'axis',
    backgroundColor: 'rgba(40, 40, 40, 0.95)',
    borderColor: '#555',
    borderWidth: 1,
    textStyle: { color: '#e8e8e8', fontSize: 12 },
    formatter: (params: any[]) => {
      const freq = params[0]?.axisValue ?? 0
      let html = `<div style="font-weight:500; margin-bottom: 4px">${freq} MHz</div>`
      params.forEach((p: any) => {
        html += `<div style="color:${p.color}; margin-top: 2px">${p.seriesName}: ${p.value?.toFixed(2) ?? '-'} dBm</div>`
      })
      return html
    }
  },
  xAxis: {
    type: 'category',
    name: t('chart.frequency'),
    nameLocation: 'middle',
    nameGap: 25,
    nameTextStyle: { color: '#b0b0b0', fontSize: 12 },
    data: state.frequencies || [],
    axisLine: { lineStyle: { color: '#555' } },
    axisLabel: {
      color: '#b0b0b0',
      fontSize: 11,
      formatter: (val: number) => `${val}`
    },
    splitLine: { show: false }
  },
  yAxis: {
    type: 'value',
    name: t('chart.power'),
    nameTextStyle: { color: '#b0b0b0', fontSize: 12 },
    axisLine: { lineStyle: { color: '#555' } },
    axisLabel: { color: '#b0b0b0', fontSize: 11 },
    splitLine: {
      lineStyle: {
        color: '#4a4a4a',
        type: 'dashed'
      }
    }
  },
  series: [
    {
      name: t('chart.dutPower'),
      type: 'line',
      data: state.dut_powers || [],
      smooth: true,
      symbol: 'circle',
      symbolSize: 6,
      lineStyle: { color: '#ff9500', width: 2.5 },
      itemStyle: { color: '#ff9500', borderColor: '#ffaa33', borderWidth: 1 },
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            { offset: 0, color: 'rgba(255, 149, 0, 0.2)' },
            { offset: 1, color: 'rgba(255, 149, 0, 0.02)' }
          ]
        }
      }
    },
    {
      name: t('chart.rsaPower'),
      type: 'line',
      data: state.rsa_powers || [],
      smooth: true,
      symbol: 'circle',
      symbolSize: 6,
      lineStyle: { color: '#00a6ff', width: 2.5 },
      itemStyle: { color: '#00a6ff', borderColor: '#33b8ff', borderWidth: 1 },
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            { offset: 0, color: 'rgba(0, 166, 255, 0.2)' },
            { offset: 1, color: 'rgba(0, 166, 255, 0.02)' }
          ]
        }
      }
    }
  ]
}))

// 方法
const refreshVisaResources = async () => {
  isRefreshing.value = true
  try {
    const res = await client.list_visa_resources()
    visaResources.value = res.result || []
    MessagePlugin.success(
      t('message.refreshSuccess', { count: visaResources.value.length }),
      undefined,
      instance?.appContext
    )
  } catch (_e) {
    MessagePlugin.error(t('message.refreshFailed'), undefined, instance?.appContext)
  } finally {
    isRefreshing.value = false
  }
}

const toggleDutConnection = async () => {
  connectingStatus.dut = true
  try {
    if (state.dut_connected) {
      await client.disconnect_instrument('DUT')
      MessagePlugin.info(
        t('message.disconnected', { name: 'DUT' }),
        undefined,
        instance?.appContext
      )
    } else {
      if (!dutVisaAddress.value) {
        MessagePlugin.warning(t('message.selectVisa'), undefined, instance?.appContext)
        return
      }
      const res = await client.connect_instrument({
        instrument_type: 'DUT',
        visa_address: dutVisaAddress.value,
        channel: dutChannel.value
      })
      if (res.result?.success) {
        MessagePlugin.success(
          t('message.connected', { name: 'DUT' }),
          undefined,
          instance?.appContext
        )
      } else {
        MessagePlugin.error(
          res.result?.message || t('message.connectFailed'),
          undefined,
          instance?.appContext
        )
      }
    }
  } finally {
    connectingStatus.dut = false
  }
}

const toggleDgConnection = async () => {
  connectingStatus.dg = true
  try {
    if (state.dg_connected) {
      await client.disconnect_instrument('DG')
      MessagePlugin.info(t('message.disconnected', { name: 'DG' }), undefined, instance?.appContext)
    } else {
      if (!dgVisaAddress.value) {
        MessagePlugin.warning(t('message.selectVisa'), undefined, instance?.appContext)
        return
      }
      const res = await client.connect_instrument({
        instrument_type: 'DG',
        visa_address: dgVisaAddress.value,
        channel: dgChannel.value
      })
      if (res.result?.success) {
        MessagePlugin.success(
          t('message.connected', { name: 'DG' }),
          undefined,
          instance?.appContext
        )
      } else {
        MessagePlugin.error(
          res.result?.message || t('message.connectFailed'),
          undefined,
          instance?.appContext
        )
      }
    }
  } finally {
    connectingStatus.dg = false
  }
}

const toggleRsaConnection = async () => {
  connectingStatus.rsa = true
  try {
    if (state.rsa_connected) {
      await client.disconnect_instrument('RSA')
      MessagePlugin.info(
        t('message.disconnected', { name: 'RSA' }),
        undefined,
        instance?.appContext
      )
    } else {
      if (!rsaVisaAddress.value) {
        MessagePlugin.warning(t('message.selectVisa'), undefined, instance?.appContext)
        return
      }
      const res = await client.connect_instrument({
        instrument_type: 'RSA',
        visa_address: rsaVisaAddress.value,
        channel: rsaChannel.value
      })
      if (res.result?.success) {
        MessagePlugin.success(
          t('message.connected', { name: 'RSA' }),
          undefined,
          instance?.appContext
        )
      } else {
        MessagePlugin.error(
          res.result?.message || t('message.connectFailed'),
          undefined,
          instance?.appContext
        )
      }
    }
  } finally {
    connectingStatus.rsa = false
  }
}

const startTest = async () => {
  const res = await client.start_flatness_test({
    start_frequency: startFrequency.value * 1e6,
    stop_frequency: stopFrequency.value * 1e6,
    scan_points: scanPoints.value
  })
  if (res.result?.success) {
    MessagePlugin.success(t('message.testStarted'), undefined, instance?.appContext)
  } else {
    MessagePlugin.error(
      res.result?.message || t('message.testStartFailed'),
      undefined,
      instance?.appContext
    )
  }
}

const stopTest = async () => {
  const res = await client.stop_flatness_test()
  if (res.result?.success) {
    MessagePlugin.info(t('message.testStopped'), undefined, instance?.appContext)
  }
}

const clearData = async () => {
  await client.clear_test_data()
  MessagePlugin.info(t('message.dataCleared'), undefined, instance?.appContext)
}

onMounted(() => {
  refreshVisaResources()
})
</script>

<style scoped lang="less">
.flatness-test {
  height: 100%;
  background: var(--app-bg-color);
  color: var(--text-primary);
  display: flex;
  flex-direction: column;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  overflow: hidden;

  .header {
    flex-shrink: 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 20px;
    background: var(--card-bg-start);
    border-bottom: 1px solid var(--border-primary);
    box-shadow: var(--shadow-sm);

    .title {
      font-size: 18px;
      font-weight: 500;
      color: var(--text-primary);
      margin: 0;
      letter-spacing: 0.3px;
    }
  }

  .main-content {
    flex: 1;
    display: flex;
    gap: 0;
    padding: 0;
    overflow: hidden;
    min-height: 0;

    .config-panel {
      width: 360px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      padding: 16px 12px;
      overflow-y: auto;
      overflow-x: hidden;
      flex-shrink: 0;
      background: var(--card-bg-end);
      border-right: 1px solid var(--border-primary);

      .instrument-card {
        background: var(--card-bg-start);
        border: 1px solid var(--border-primary);
        border-radius: 4px;
        overflow: hidden;
        transition: all 0.2s;
        flex-shrink: 0;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.3);

        &:hover {
          border-color: var(--border-divider);
          background: var(--card-bg-end);
        }

        .card-header {
          display: flex;
          justify-content: space-between;
          align-items: center;
          padding: 10px 14px;
          background: var(--table-header-bg);
          border-bottom: 1px solid var(--border-primary);

          .card-title {
            font-size: 13px;
            font-weight: 500;
            color: var(--text-primary);
            letter-spacing: 0.2px;
          }

          .status-dot {
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: #666666;
            transition: all 0.2s;
            border: 1px solid #4a4a4a;

            &.connected {
              background: #ff9500;
              border-color: #ffaa33;
              box-shadow: 0 0 6px rgba(255, 149, 0, 0.6);
            }
          }
        }

        .card-body {
          padding: 14px;

          .form-row {
            margin-bottom: 12px;

            &:last-child {
              margin-bottom: 0;
            }

            label {
              display: block;
              font-size: 11px;
              color: #b0b0b0;
              margin-bottom: 6px;
              font-weight: 400;
              text-transform: uppercase;
              letter-spacing: 0.5px;
            }
          }
        }
      }
    }

    .chart-panel {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 12px;
      padding: 16px;
      min-width: 0;
      min-height: 0;
      overflow: hidden;
      background: var(--chart-panel-bg);

      .chart-container {
        flex: 1;
        background: var(--card-bg-start);
        border: 1px solid var(--border-primary);
        border-radius: 4px;
        padding: 16px;
        display: flex;
        flex-direction: column;
        min-height: 0;
        overflow: hidden;
        box-shadow: var(--shadow-sm);

        .chart-header {
          display: flex;
          justify-content: space-between;
          align-items: center;
          margin-bottom: 16px;
          padding-bottom: 12px;
          border-bottom: 1px solid var(--border-primary);

          .chart-title {
            font-size: 14px;
            font-weight: 500;
            color: var(--text-primary);
            letter-spacing: 0.2px;
          }

          .chart-legend {
            display: flex;
            gap: 24px;

            .legend-item {
              display: flex;
              align-items: center;
              gap: 8px;
              font-size: 12px;
              color: var(--text-secondary);

              .legend-line {
                width: 24px;
                height: 2px;
                border-radius: 1px;
              }

              &.dut .legend-line {
                background: #ff9500;
              }

              &.rsa .legend-line {
                background: #00a6ff;
              }
            }
          }
        }

        .chart {
          flex: 1;
          min-height: 0;
          width: 100%;
          height: 100%;
        }
      }

      .control-bar {
        flex-shrink: 0;
        display: flex;
        align-items: center;
        gap: 20px;
        padding: 14px 16px;
        background: var(--card-bg-start);
        border: 1px solid var(--border-primary);
        border-radius: 4px;
        box-shadow: var(--shadow-sm);

        .progress-section {
          flex: 1;
          display: flex;
          flex-direction: column;
          gap: 8px;

          .status-text {
            font-size: 12px;
            color: var(--text-secondary);
          }
        }

        .button-section {
          display: flex;
          gap: 8px;
        }
      }
    }
  }
}
</style>
