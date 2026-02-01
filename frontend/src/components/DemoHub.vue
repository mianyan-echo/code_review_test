<template>
  <div class="demo-hub">
    <aside class="nav">
      <div class="nav-header">
        <div class="nav-title">{{ t('demoHub.title') }}</div>
        <div class="nav-subtitle">{{ t('demoHub.subtitle') }}</div>
      </div>

      <div class="nav-menu">
        <r-menu v-model="activeKey" :default-expanded="defaultExpanded" style="width: 100%">
          <r-sub-menu value="basic" :title="t('demoHub.basicGroup')">
            <r-menu-item
              v-for="item in basicItems"
              :key="item.key"
              :value="item.key"
              :title="item.title"
            >
              {{ item.title }}
            </r-menu-item>
          </r-sub-menu>

          <r-sub-menu value="advanced" :title="t('demoHub.advancedGroup')">
            <r-menu-item
              v-for="item in advancedItems"
              :key="item.key"
              :value="item.key"
              :title="item.title"
            >
              {{ item.title }}
            </r-menu-item>
          </r-sub-menu>
        </r-menu>
      </div>
    </aside>

    <main class="content">
      <component :is="activeComponent" />
    </main>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { RMenu, RMenuItem, RSubMenu } from '@rigol/rdesign'

import ActionDemo from '@/components/demos/ActionDemo.vue'
import AttributesDemo from '@/components/demos/AttributesDemo.vue'
import NoticeDemo from '@/components/demos/NoticeDemo.vue'
import LoggingDemo from '@/components/demos/LoggingDemo.vue'
import PyvisaScpiDemo from '@/components/demos/PyvisaScpiDemo.vue'
import FlatnessWithDbDemo from '@/components/flatness/FlatnessWithDbDemo.vue'

type MenuItem = { key: string; title: string; component: any }

const { t } = useI18n()

const basicItems = computed<MenuItem[]>(() => [
  { key: 'action', title: t('demoHub.menu.action'), component: ActionDemo },
  { key: 'attributes', title: t('demoHub.menu.attributes'), component: AttributesDemo },
  { key: 'notice', title: t('demoHub.menu.notice'), component: NoticeDemo },
  { key: 'logging', title: t('demoHub.menu.logging'), component: LoggingDemo },
  { key: 'pyvisa', title: t('demoHub.menu.pyvisa'), component: PyvisaScpiDemo }
])

const advancedItems = computed<MenuItem[]>(() => [
  { key: 'flatness', title: t('demoHub.menu.flatness'), component: FlatnessWithDbDemo }
])

const activeKey = ref<string>('action')
const defaultExpanded = ref(['basic', 'advanced'])

const activeComponent = computed(() => {
  const all = [...basicItems.value, ...advancedItems.value]
  return all.find((x) => x.key === activeKey.value)?.component ?? ActionDemo
})
</script>

<style scoped lang="less">
.demo-hub {
  height: 100vh;
  display: flex;
  background: var(--app-bg-color);
  color: var(--text-primary);
  overflow: hidden;

  .nav {
    width: 320px;
    flex-shrink: 0;
    display: flex;
    flex-direction: column;
    background: var(--card-bg-start);
    border-right: 1px solid var(--border-primary);
    padding: 14px 12px;

    .nav-header {
      flex-shrink: 0;
      padding: 8px 8px 12px;
      border-bottom: 1px solid var(--border-primary);
      margin-bottom: 12px;

      .nav-title {
        font-size: 14px;
        font-weight: 600;
        letter-spacing: 0.2px;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }

      .nav-subtitle {
        margin-top: 4px;
        font-size: 12px;
        color: var(--text-secondary);
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
    }

    .nav-menu {
      flex: 1;
      min-height: 0;
      overflow: auto;
    }
  }

  .content {
    flex: 1;
    min-width: 0;
    min-height: 0;
    overflow: auto;
    padding: 16px;
  }
}
</style>
