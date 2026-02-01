<template>
  <div class="page">
    <div class="header">
      <div class="title">{{ t('demo.attributes.title') }}</div>
      <div class="desc">
        {{ t('demo.attributes.desc') }}
      </div>
    </div>

    <div class="card">
      <div class="row">
        <div class="kv">
          <div class="k">{{ t('demo.attributes.status') }}</div>
          <div class="v">{{ state.status }}</div>
        </div>
        <div class="kv">
          <div class="k">{{ t('demo.attributes.step') }}</div>
          <div class="v">{{ state.current_step }}/{{ state.total_steps }}</div>
        </div>
      </div>

      <div class="row">
        <div class="kv wide">
          <div class="k">{{ t('demo.attributes.message') }}</div>
          <div class="v">{{ state.message || '-' }}</div>
        </div>
      </div>

      <div class="progress">
        <r-progress :percentage="state.progress_percent || 0" :stroke-width="12" />
      </div>

      <div class="actions">
        <r-input-number v-model="totalSteps" :min="1" :max="200" :step="1" style="width: 160px" />
        <r-input-number
          v-model="intervalMs"
          :min="100"
          :max="5000"
          :step="100"
          style="width: 160px"
        />
        <r-button theme="primary" @click="start">{{ t('demo.attributes.start') }}</r-button>
        <r-button theme="danger" @click="stop">{{ t('demo.attributes.stop') }}</r-button>
        <r-button @click="reset">{{ t('demo.attributes.reset') }}</r-button>
      </div>
    </div>

    <div class="card">
      <div class="card-title">{{ t('demo.attributes.steps') }}</div>
      <div class="steps">
        <div v-for="(s, idx) in state.steps || []" :key="idx" class="step">{{ s }}</div>
        <div v-if="!(state.steps || []).length" class="empty">{{ t('demo.common.none') }}</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { getCurrentInstance, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { MessagePlugin, RButton, RInputNumber, RProgress } from '@rigol/rdesign'

import { Client } from '@/stub/self/actions'
import { useDemoTask } from '@/stub/self/attributes'

const instance = getCurrentInstance()
const client = new Client()
const { t } = useI18n()
const store = useDemoTask()
const { state } = store

const totalSteps = ref<number>(10)
const intervalMs = ref<number>(500)

const start = async () => {
  try {
    const res = await client.demo_task_start(totalSteps.value, intervalMs.value / 1000)
    if (!res.result) {
      MessagePlugin.warning(t('demo.attributes.alreadyRunning'), undefined, instance?.appContext)
    }
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.attributes.startFailed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  }
}

const stop = async () => {
  try {
    await client.demo_task_stop()
    MessagePlugin.info(t('demo.attributes.stopSent'), undefined, instance?.appContext)
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.attributes.stopFailed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  }
}

const reset = async () => {
  try {
    await client.demo_task_reset()
    MessagePlugin.success(t('demo.attributes.resetDone'), undefined, instance?.appContext)
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.attributes.resetFailed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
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
      margin-bottom: 10px;

      .kv {
        .k {
          font-size: 11px;
          color: var(--text-secondary);
          margin-bottom: 6px;
          text-transform: uppercase;
          letter-spacing: 0.5px;
        }

        .v {
          font-size: 12px;
          color: var(--text-primary);
        }

        &.wide {
          grid-column: 1 / -1;
        }
      }
    }

    .progress {
      margin: 8px 0 12px;
    }

    .actions {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      align-items: center;
    }

    .steps {
      display: flex;
      flex-direction: column;
      gap: 6px;

      .step {
        padding: 8px 10px;
        border: 1px solid var(--border-primary);
        border-radius: 4px;
        background: var(--info-item-bg);
        font-size: 12px;
      }

      .empty {
        font-size: 12px;
        color: var(--text-secondary);
      }
    }
  }
}
</style>
