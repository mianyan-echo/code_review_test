<template>
  <div class="page">
    <div class="header">
      <div class="title">{{ t('demo.logging.title') }}</div>
      <div class="desc">
        {{ t('demo.logging.desc') }}
      </div>
    </div>

    <div class="card">
      <div class="row">
        <div class="field">
          <div class="label">{{ t('demo.logging.lines') }}</div>
          <r-input-number v-model="lines" :min="1" :max="50" :step="1" style="width: 180px" />
        </div>
      </div>

      <div class="actions">
        <r-button theme="primary" :loading="loading" @click="emit">
          {{ t('demo.logging.emit') }}
        </r-button>
      </div>

      <div class="tip">
        - {{ t('demo.logging.tip1') }}<br />
        - {{ t('demo.logging.tip2') }}
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { getCurrentInstance, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { MessagePlugin, RButton, RInputNumber } from '@rigol/rdesign'

import { Client } from '@/stub/self/actions'

const instance = getCurrentInstance()
const client = new Client()
const { t } = useI18n()

const lines = ref<number>(8)
const loading = ref(false)

const emit = async () => {
  loading.value = true
  try {
    const res = await client.demo_logging_emit(lines.value)
    if (res.result) {
      MessagePlugin.success(t('demo.logging.ok'), undefined, instance?.appContext)
    }
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.logging.failed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  } finally {
    loading.value = false
  }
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
      line-height: 1.6;
    }
  }

  .card {
    flex: 1;
    min-height: 0;
    background: var(--card-bg-start);
    border: 1px solid var(--border-primary);
    border-radius: 4px;
    padding: 14px;

    .row {
      .field .label {
        font-size: 11px;
        color: var(--text-secondary);
        margin-bottom: 6px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
      }
    }

    .actions {
      margin-top: 10px;
      display: flex;
      gap: 8px;
    }

    .tip {
      margin-top: 12px;
      font-size: 12px;
      color: var(--text-secondary);
      line-height: 1.6;
    }
  }
}
</style>
