<template>
  <r-config-provider :global-config="globalConfig">
    <router-view />
  </r-config-provider>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { merge } from 'lodash-es'
import { RConfigProvider, locale as rdesignLocale, type GlobalConfigProvider } from '@rigol/rdesign'


const { locale } = useI18n()

const defaultConfig = {}

const globalConfig = computed<GlobalConfigProvider>(() => {
  return merge(
    {},
    defaultConfig,
    rdesignLocale[locale.value.replace('-', '_') as keyof typeof rdesignLocale]
  ) as unknown as GlobalConfigProvider
})
</script>

<style scoped lang="less"></style>
