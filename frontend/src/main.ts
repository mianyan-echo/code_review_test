import { createApp } from 'vue'
import RigolUVAPI, { setupI18n } from '@rigol/uv-api'
import App from '@/App.vue'
import messages from '@/locale'
import router from '@/router'

import './styles/index.less'
import '@rigol/rdesign/dist/style.css'

const app = createApp(App)

app.use(setupI18n({
  messages
}))

app.use(RigolUVAPI, {
  appId: import.meta.env.VITE_APP_ID,
})
app.use(router)
app.mount('#app')
