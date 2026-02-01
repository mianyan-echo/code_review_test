<template>
  <div class="page">
    <div class="header">
      <div class="title">{{ t('demo.action.title') }}</div>
      <div class="desc">{{ t('demo.action.desc') }}</div>
    </div>

    <div class="card">
      <div class="form">
        <div class="row">
          <div class="field">
            <div class="label">number</div>
            <r-input-number v-model="number" :min="-999999" :max="999999" style="width: 100%" />
          </div>
          <div class="field">
            <div class="label">text</div>
            <r-input v-model="text" placeholder="hello" style="width: 100%" />
          </div>
        </div>

        <div class="row">
          <div class="field">
            <div class="label">{{ t('demo.action.numbersCsv') }}</div>
            <r-input v-model="numbersCsv" placeholder="1,2,3" style="width: 100%" />
          </div>
          <div class="field">
            <div class="label">{{ t('demo.action.whenIso') }}</div>
            <r-input v-model="whenIso" placeholder="2026-01-08T12:34:56" style="width: 100%" />
          </div>
        </div>

        <div class="row">
          <div class="field">
            <div class="label">{{ t('demo.action.mappingJson') }}</div>
            <r-textarea v-model="mappingJson" :autosize="{ minRows: 5, maxRows: 10 }" />
          </div>
          <div class="field">
            <div class="label">{{ t('demo.action.payloadBytes') }}</div>
            <r-textarea
              v-model="u32Csv"
              :autosize="{ minRows: 5, maxRows: 10 }"
              placeholder="1,2,3,4"
            />
          </div>
        </div>

        <div class="actions">
          <r-button theme="primary" :loading="loading" @click="run">
            {{ t('demo.common.runAction') }}
          </r-button>
          <r-button @click="fillSample">{{ t('demo.common.fillSample') }}</r-button>
          <r-button @click="clear">{{ t('demo.common.clear') }}</r-button>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">{{ t('demo.action.resultTitle') }}</div>
      <pre class="pre">{{ resultText }}</pre>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, getCurrentInstance, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { MessagePlugin, RButton, RInput, RInputNumber, RTextarea } from '@rigol/rdesign'

import { Client, type DemoActionPayload } from '@/stub/self/actions'

const client = new Client()
const { t } = useI18n()

const instance = getCurrentInstance()

const loading = ref(false)
const number = ref<number>(1)
const text = ref<string>('hello')
const numbersCsv = ref<string>('1,2,3')
const whenIso = ref<string>(new Date().toISOString())
const mappingJson = ref<string>(JSON.stringify({ a: 1, b: 2.5, c: 'x' }, null, 2))
const u32Csv = ref<string>('1,2,3,4')

const result = ref<any>(null)
const resultText = computed(() => JSON.stringify(result.value, null, 2))

const parseNumbersCsv = (value: string): number[] =>
  value
    .split(',')
    .map((s) => s.trim())
    .filter(Boolean)
    .map(Number)
    .filter(Number.isFinite)

const parseU32Csv = (value: string): Uint32Array =>
  new Uint32Array(parseNumbersCsv(value).map((n) => Math.min(n >>> 0, 0xffffffff)))

const run = async () => {
  loading.value = true
  try {
    let mapping: any = {}
    try {
      mapping = mappingJson.value ? JSON.parse(mappingJson.value) : {}
    } catch (e) {
      MessagePlugin.error(
        t('demo.action.mappingJsonParseFailed', { error: String(e) }),
        undefined,
        instance?.appContext
      )
      return
    }

    const payload: DemoActionPayload = {
      number: number.value,
      text: text.value,
      numbers: parseNumbersCsv(numbersCsv.value),
      mapping,
      when: whenIso.value || new Date().toISOString(),
      // @msgpack/msgpack 会把 TypedArray 编码为 bin（decode 后为 Uint8Array）
      // 后端收到 bytes（Python bytes）
      payload_bytes: parseU32Csv(u32Csv.value)
    }

    const res = await client.demo_action_echo(payload)
    result.value = res.result
    MessagePlugin.success(t('demo.action.callSuccess'), undefined, instance?.appContext)
  } catch (e: any) {
    MessagePlugin.error(t('demo.action.callFailed', { error: String(e) }), undefined, instance?.appContext)
  } finally {
    loading.value = false
  }
}

const fillSample = () => {
  number.value = 42
  text.value = 'hello uvapi'
  numbersCsv.value = '1, 2.5, 3'
  whenIso.value = new Date().toISOString()
  mappingJson.value = JSON.stringify({ a: 1, list: [1, 2, 3], ok: true }, null, 2)
  u32Csv.value = '1,2,3,4294967295'
}

const clear = () => {
  number.value = 1
  text.value = ''
  numbersCsv.value = ''
  whenIso.value = ''
  mappingJson.value = '{}'
  u32Csv.value = ''
  result.value = null
}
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

      .field .label {
        font-size: 11px;
        color: var(--text-secondary);
        margin-bottom: 6px;
        letter-spacing: 0.5px;
        text-transform: uppercase;
      }
    }

    .actions {
      display: flex;
      gap: 8px;
      margin-top: 6px;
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
