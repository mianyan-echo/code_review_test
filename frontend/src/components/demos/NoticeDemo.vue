<template>
  <div class="page">
    <div class="header">
      <div class="title">{{ t('demo.notice.title') }}</div>
      <div class="desc">
        {{ t('demo.notice.desc') }}
      </div>
    </div>

    <div class="card">
      <div class="row">
        <div class="field">
          <div class="label">{{ t('demo.notice.fieldTitle') }}</div>
          <r-input
            v-model="title"
            :placeholder="t('demo.notice.placeholderTitle')"
            style="width: 100%"
          />
        </div>
        <div class="field">
          <div class="label">{{ t('demo.notice.fieldContent') }}</div>
          <r-input
            v-model="content"
            :placeholder="t('demo.notice.placeholderContent')"
            style="width: 100%"
          />
        </div>
      </div>

      <div class="actions">
        <r-button theme="primary" :loading="loading" @click="send">
          {{ t('demo.common.send') }}
        </r-button>
        <r-button @click="fillSample">{{ t('demo.common.fillSample') }}</r-button>
      </div>

      <div class="tip">
        - <code>{{ t('demo.notice.tip1') }}</code
        ><br />
        - <code>{{ t('demo.notice.tip2', { payload: callbackPayloadExample }) }}</code
        ><br />
        - <code>{{ t('demo.notice.tip3') }}</code>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { getCurrentInstance, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { MessagePlugin, RButton, RInput } from '@rigol/rdesign'

import { Client } from '@/stub/self/actions'

const instance = getCurrentInstance()
const client = new Client()
const { t } = useI18n()

const title = ref('Demo 通知')
const content = ref('这是一条带按钮回调的通知')
const loading = ref(false)
const callbackPayloadExample = '{ action: "confirm" | "later" }'

const send = async () => {
  loading.value = true
  try {
    const res = await client.demo_notice_send(title.value, content.value)
    if (res.result) {
      MessagePlugin.success(t('demo.notice.sentOk'), undefined, instance?.appContext)
    } else {
      MessagePlugin.warning(t('demo.notice.sentFailed'), undefined, instance?.appContext)
    }
  } catch (e: any) {
    MessagePlugin.error(
      t('demo.notice.sendFailedWithError', { error: String(e) }),
      undefined,
      instance?.appContext
    )
  } finally {
    loading.value = false
  }
}

const fillSample = () => {
  title.value = `Demo 通知 ${new Date().toLocaleTimeString()}`
  content.value = t('demo.notice.sampleContent')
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
    flex: 1;
    min-height: 0;
    background: var(--card-bg-start);
    border: 1px solid var(--border-primary);
    border-radius: 4px;
    padding: 14px;

    .row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin-bottom: 12px;

      .field .label {
        font-size: 11px;
        color: var(--text-secondary);
        margin-bottom: 6px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
      }
    }

    .actions {
      display: flex;
      gap: 8px;
    }

    .tip {
      margin-top: 12px;
      font-size: 12px;
      color: var(--text-secondary);
      line-height: 1.6;

      code {
        background: var(--info-item-bg);
        padding: 2px 6px;
        border-radius: 3px;
        border: 1px solid var(--border-primary);
        color: var(--text-accent);
      }
    }
  }
}
</style>
