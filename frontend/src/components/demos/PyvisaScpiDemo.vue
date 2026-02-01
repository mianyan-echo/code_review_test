<template>
  <div class="page">
    <div class="header">
      <div class="title">{{ t('demo.pyvisa.title') }}</div>
      <div class="desc">
        {{ t('demo.pyvisa.desc', { uvBackend }) }}
      </div>
    </div>

    <div class="card">
      <div class="row">
        <div class="field">
          <div class="label">{{ t('demo.pyvisa.visa') }}</div>
          <r-select
            v-model="visaAddress"
            :options="visaOptions"
            filterable
            :placeholder="t('demo.pyvisa.placeholderVisa')"
            style="width: 100%"
          />
        </div>
        <div class="field">
          <div class="label">{{ t('demo.pyvisa.timeoutMs') }}</div>
          <r-input-number
            v-model="timeoutMs"
            :min="100"
            :max="60000"
            :step="100"
            style="width: 180px"
          />
        </div>
      </div>

      <div class="row">
        <div class="field wide">
          <div class="label">{{ t('demo.pyvisa.command') }}</div>
          <r-input v-model="command" placeholder="*IDN?" style="width: 100%" />
        </div>
      </div>

      <div class="actions">
        <r-button :loading="refreshing" @click="refreshVisa">
          {{ t('demo.pyvisa.refreshVisa') }}
        </r-button>
        <r-button theme="primary" :loading="loading" @click="query">
          {{ t('demo.pyvisa.query') }}
        </r-button>
        <r-button theme="default" :loading="loading" @click="write">
          {{ t('demo.pyvisa.write') }}
        </r-button>
      </div>

      <div class="tip">
        - {{ t('demo.pyvisa.tip1') }}<br />
        - {{ t('demo.pyvisa.tip2') }}
      </div>
    </div>

    <div class="card">
      <div class="card-title">{{ t('demo.pyvisa.result') }}</div>
      <pre class="pre">{{ output }}</pre>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, getCurrentInstance, onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { MessagePlugin, RButton, RInput, RInputNumber, RSelect } from '@rigol/rdesign'

import { Client, type DemoScpiQueryRequest } from '@/stub/self/actions'

const instance = getCurrentInstance()
const client = new Client()
const { t } = useI18n()
const uvBackend = '@uv'

const visaResources = ref<string[]>([])
const visaAddress = ref<string>('')
const command = ref<string>('*IDN?')
const timeoutMs = ref<number>(5000)

const refreshing = ref(false)
const loading = ref(false)
const output = ref<string>('')

const visaOptions = computed(() => visaResources.value.map((x) => ({ label: x, value: x })))

const refreshVisa = async () => {
  refreshing.value = true
  try {
    const res = await client.list_visa_resources()
    visaResources.value = res.result || []
    if (!visaAddress.value && visaResources.value.length) {
      visaAddress.value = visaResources.value[0]
    }
    MessagePlugin.success(
      t('demo.pyvisa.refreshOk', { count: visaResources.value.length }),
      undefined,
      instance?.appContext
    )
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.pyvisa.refreshFailed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  } finally {
    refreshing.value = false
  }
}

const query = async () => {
  if (!visaAddress.value) {
    MessagePlugin.warning(t('demo.pyvisa.needVisa'), undefined, instance?.appContext)
    return
  }
  loading.value = true
  try {
    const request: DemoScpiQueryRequest = {
      visa_address: visaAddress.value,
      command: command.value,
      timeout_ms: timeoutMs.value
    }
    const res = await client.demo_scpi_query(request)
    output.value = JSON.stringify(res.result, null, 2)
    if (res.result?.ok) {
      MessagePlugin.success(t('demo.pyvisa.queryOk'), undefined, instance?.appContext)
    } else {
      MessagePlugin.warning(t('demo.pyvisa.queryWarn'), undefined, instance?.appContext)
    }
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.pyvisa.queryFailed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  } finally {
    loading.value = false
  }
}

const write = async () => {
  if (!visaAddress.value) {
    MessagePlugin.warning(t('demo.pyvisa.needVisa'), undefined, instance?.appContext)
    return
  }
  loading.value = true
  try {
    const res = await client.demo_scpi_write(visaAddress.value, command.value, timeoutMs.value)
    output.value = JSON.stringify(res.result, null, 2)
    MessagePlugin.success(t('demo.pyvisa.writeOk'), undefined, instance?.appContext)
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.pyvisa.writeFailed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  refreshVisa()
})
</script>

<style scoped lang="less">
.page {
  min-height: 100%;
  display: flex;
  flex-direction: column;
  gap: 12px;

  .header {
    .title {
      font-size: 14px;
      font-weight: 600;
    }

    .desc {
      margin-top: 4px;
      font-size: 12px;
      line-height: 1.6;
    }
  }

  .card {
    background: var(--card-bg-start);
    border: 1px solid var(--border-primary);
    border-radius: 4px;
    padding: 14px;

    &:last-child {
      flex: 1;
      min-height: 0;
    }

    .card-title {
      font-size: 13px;
      margin-bottom: 10px;
      color: var(--text-primary);
    }

    .row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin-bottom: 12px;

      .field {
        .label {
          font-size: 11px;
          color: var(--text-secondary);
          margin-bottom: 6px;
          text-transform: uppercase;
          letter-spacing: 0.5px;
        }

        &.wide {
          grid-column: 1 / -1;
        }
      }
    }

    .actions {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    .tip {
      margin-top: 12px;
      font-size: 12px;
      color: var(--text-secondary);
      line-height: 1.6;
    }

    .pre {
      margin: 0;
      white-space: pre-wrap;
      word-break: break-word;
      font-size: 12px;
      color: var(--text-primary);
    }
  }
}
</style>
