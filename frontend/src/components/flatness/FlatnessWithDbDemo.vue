<template>
  <div class="page" :class="{ 'page--test': view === 'test' }">
    <div class="header">
      <div class="title">{{ t('demo.flatness.title') }}</div>
      <div class="desc">
        {{ t('demo.flatness.desc') }}
      </div>
    </div>

    <div class="toolbar">
      <div class="left">
        <r-button :theme="view === 'test' ? 'primary' : 'default'" @click="view = 'test'">
          {{ t('demo.common.testTab') }}
        </r-button>
        <r-button :theme="view === 'history' ? 'primary' : 'default'" @click="view = 'history'">
          {{ t('demo.common.historyTab') }}
        </r-button>
      </div>

      <div class="right">
        <r-input
          v-model="note"
          :placeholder="t('demo.flatness.notePlaceholder')"
          style="width: 260px"
        />
        <r-button theme="primary" :loading="saving" @click="save">
          {{ t('demo.common.saveCurrent') }}
        </r-button>
      </div>
    </div>

    <div v-show="view === 'test'" class="content">
      <FlatnessTest />
    </div>

    <div v-show="view === 'history'" class="history">
      <div class="history-left">
        <div class="history-header">
          <div class="history-title">{{ t('demo.flatness.historyTitle') }}</div>
          <div class="history-actions">
            <r-input-number v-model="limit" :min="1" :max="200" :step="1" style="width: 140px" />
            <r-button :loading="loading" @click="refresh">{{ t('demo.common.refresh') }}</r-button>
          </div>
        </div>

        <div class="runs">
          <div
            v-for="(r, idx) in runs"
            :key="r.id ?? idx"
            class="run-item"
            :class="{ active: selectedId === (r.id ?? null), disabled: !r.id }"
            @click="r.id && select(r.id)"
          >
            <div class="run-title">#{{ r.id ?? '-' }} · {{ formatTime(r.created_at) }}</div>
            <div class="run-sub">
              {{ ((r.start_frequency ?? 0) / 1e6).toFixed(2) }}–{{
                ((r.stop_frequency ?? 0) / 1e6).toFixed(2)
              }}
              MHz · {{ r.scan_points ?? 0 }} 点
            </div>
            <div class="run-sub">
              DUT Δ={{ r.dut_flatness ?? '-' }} dB · RSA Δ={{ r.rsa_flatness ?? '-' }} dB
            </div>
          </div>
          <div v-if="!runs.length" class="empty">{{ t('demo.common.none') }}</div>
        </div>
      </div>

      <div class="history-right">
        <div class="history-title">{{ t('demo.common.detail') }}</div>
        <pre class="pre">{{ detailText }}</pre>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, getCurrentInstance, onMounted, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { MessagePlugin, RButton, RInput, RInputNumber } from '@rigol/rdesign'

import FlatnessTest from '@/components/flatness/FlatnessTest.vue'
import { Client, type FlatnessRunRead } from '@/stub/self/actions'

const instance = getCurrentInstance()
const client = new Client()
const { t } = useI18n()

const view = ref<'test' | 'history'>('test')
const note = ref('')
const saving = ref(false)

const runs = ref<FlatnessRunRead[]>([])
const selectedId = ref<number | null>(null)
const detail = ref<FlatnessRunRead | null>(null)
const loading = ref(false)
const limit = ref(50)

const detailText = computed(() =>
  detail.value ? JSON.stringify(detail.value, null, 2) : t('demo.flatness.selectHint')
)

const formatTime = (time: any): string => {
  try {
    return new Date(time).toLocaleString()
  } catch {
    return String(time)
  }
}

const save = async () => {
  saving.value = true
  try {
    const res = await client.save_flatness_run(note.value || '')
    if (res.result) {
      MessagePlugin.success(
        t('demo.flatness.saveOk', { id: res.result }),
        undefined,
        instance?.appContext
      )
      note.value = ''
      await refresh()
    }
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.flatness.saveFailed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  } finally {
    saving.value = false
  }
}

const refresh = async () => {
  loading.value = true
  try {
    const res = await client.list_flatness_runs(limit.value)
    runs.value = res.result || []
    const firstId = runs.value[0]?.id
    if (firstId && selectedId.value == null) {
      await select(firstId)
    }
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.flatness.refreshFailed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  } finally {
    loading.value = false
  }
}

const select = async (id: number) => {
  selectedId.value = id
  try {
    const res = await client.get_flatness_run(id)
    detail.value = res.result || null
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.flatness.loadFailed', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  }
}

onMounted(() => {
  refresh()
})
</script>

<style scoped lang="less">
.page {
  min-height: 100%;
  display: flex;
  flex-direction: column;
  gap: 12px;

  &.page--test {
    height: 100%;
    min-height: auto;
  }

  .header {
    flex-shrink: 0;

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

  .toolbar {
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 12px 14px;
    background: var(--card-bg-start);
    border: 1px solid var(--border-primary);
    border-radius: 4px;

    .left,
    .right {
      display: flex;
      align-items: center;
      gap: 8px;
    }
  }

  .content {
    flex: 1 0 800px;
    border: 1px solid var(--border-primary);
    border-radius: 4px;
    overflow: hidden;
  }

  .history {
    flex: 1;
    display: grid;
    grid-template-columns: 360px 1fr;
    gap: 12px;

    .history-left,
    .history-right {
      background: var(--card-bg-start);
      border: 1px solid var(--border-primary);
      border-radius: 4px;
      min-width: 0;
    }

    .history-header {
      padding: 12px 14px;
      border-bottom: 1px solid var(--border-primary);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;

      .history-actions {
        display: flex;
        align-items: center;
        gap: 8px;
      }
    }

    .history-title {
      font-size: 13px;
      font-weight: 600;
    }

    .history-left {
      .runs {
        padding: 10px;
        display: flex;
        flex-direction: column;
        gap: 8px;

        .run-item {
          text-align: left;
          border: 1px solid var(--border-primary);
          background: var(--info-item-bg);
          color: var(--text-primary);
          border-radius: 4px;
          padding: 10px;
          cursor: pointer;
          transition: all 0.15s;

          &:hover:not(.disabled) {
            border-color: var(--border-divider);
          }

          &.active {
            border-color: #ff9500;
            box-shadow: 0 0 0 2px rgba(255, 149, 0, 0.12);
          }

          &.disabled {
            opacity: 0.6;
            cursor: not-allowed;
          }

          .run-title {
            font-size: 12px;
            font-weight: 600;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
          }

          .run-sub {
            margin-top: 4px;
            font-size: 12px;
            color: var(--text-secondary);
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
          }
        }

        .empty {
          padding: 12px;
          color: var(--text-secondary);
          font-size: 12px;
        }
      }
    }

    .history-right {
      .history-title {
        padding: 12px 14px;
        border-bottom: 1px solid var(--border-primary);
      }

      .pre {
        margin: 0;
        padding: 12px 14px;
        white-space: pre-wrap;
        word-break: break-word;
        font-size: 12px;
        color: var(--text-primary);
      }
    }
  }
}
</style>
