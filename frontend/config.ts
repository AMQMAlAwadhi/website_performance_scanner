// Frontend configuration

export const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export const APP_CONFIG = {
  version: process.env.NEXT_PUBLIC_APP_VERSION || '1.0.2',
  enableWebSocket: process.env.NEXT_PUBLIC_ENABLE_WEBSOCKET === 'true',
  enableAnalytics: process.env.NEXT_PUBLIC_ENABLE_ANALYTICS === 'true',
  sentryDsn: process.env.NEXT_PUBLIC_SENTRY_DSN,
  analyticsId: process.env.NEXT_PUBLIC_ANALYTICS_ID,
}

export const WS_CONFIG = {
  reconnectAttempts: 5,
  reconnectDelay: 1000,
  heartbeatInterval: 30000,
}

export const SCAN_CONFIG = {
  defaultScenarios: ['homepage_load', 'regular_use_case', 'heavy_list_load', 'upfront_scripting'],
  defaultDevices: ['desktop'],
  defaultNetworks: ['wifi'],
  defaultFormats: ['html', 'json'],
  timeout: 300000, // 5 minutes
}
