import type { DataSourceKey } from './types.ts'

export interface DataSourceDefinition {
  key: DataSourceKey
  fprjId: string
  label: string
  minimum?: number
  maximum?: number
  evidence: 'reverse-engineered'
}

export const DATA_SOURCES: Record<DataSourceKey, DataSourceDefinition> = {
  hour: { key: 'hour', fprjId: '0811', label: 'Hour (0–23)', minimum: 0, maximum: 23, evidence: 'reverse-engineered' },
  hourLow: { key: 'hourLow', fprjId: '0911', label: 'Hour low digit', minimum: 0, maximum: 9, evidence: 'reverse-engineered' },
  hourHigh: { key: 'hourHigh', fprjId: '0A11', label: 'Hour high digit', minimum: 0, maximum: 2, evidence: 'reverse-engineered' },
  minute: { key: 'minute', fprjId: '1011', label: 'Minute', minimum: 0, maximum: 59, evidence: 'reverse-engineered' },
  minuteLow: { key: 'minuteLow', fprjId: '1111', label: 'Minute low digit', minimum: 0, maximum: 9, evidence: 'reverse-engineered' },
  minuteHigh: { key: 'minuteHigh', fprjId: '1211', label: 'Minute high digit', minimum: 0, maximum: 5, evidence: 'reverse-engineered' },
  second: { key: 'second', fprjId: '1811', label: 'Second', minimum: 0, maximum: 59, evidence: 'reverse-engineered' },
  secondLow: { key: 'secondLow', fprjId: '1911', label: 'Second low digit', minimum: 0, maximum: 9, evidence: 'reverse-engineered' },
  secondHigh: { key: 'secondHigh', fprjId: '1A11', label: 'Second high digit', minimum: 0, maximum: 5, evidence: 'reverse-engineered' },
  day: { key: 'day', fprjId: '1812', label: 'Day of month', minimum: 1, maximum: 31, evidence: 'reverse-engineered' },
  dayLow: { key: 'dayLow', fprjId: '1912', label: 'Day low digit', minimum: 0, maximum: 9, evidence: 'reverse-engineered' },
  dayHigh: { key: 'dayHigh', fprjId: '1A12', label: 'Day high digit', minimum: 0, maximum: 3, evidence: 'reverse-engineered' },
  weekday: { key: 'weekday', fprjId: '2012', label: 'Weekday (Sunday = 0)', minimum: 0, maximum: 6, evidence: 'reverse-engineered' },
  month: { key: 'month', fprjId: '1012', label: 'Month', minimum: 1, maximum: 12, evidence: 'reverse-engineered' },
  year: { key: 'year', fprjId: '0812', label: 'Gregorian year', evidence: 'reverse-engineered' },
  amPm: { key: 'amPm', fprjId: '0813', label: 'AM/PM', minimum: 0, maximum: 1, evidence: 'reverse-engineered' },
  weatherCondition: { key: 'weatherCondition', fprjId: '3031', label: 'Weather condition code', evidence: 'reverse-engineered' },
  temperatureC: { key: 'temperatureC', fprjId: '2031', label: 'Temperature °C', evidence: 'reverse-engineered' },
  temperatureF: { key: 'temperatureF', fprjId: '40009031', label: 'Temperature °F', evidence: 'reverse-engineered' },
  battery: { key: 'battery', fprjId: '0841', label: 'Battery percent', minimum: 0, maximum: 100, evidence: 'reverse-engineered' },
  sleepStatus: { key: 'sleepStatus', fprjId: '1841', label: 'Sleep status', minimum: 0, maximum: 1, evidence: 'reverse-engineered' },
  bluetooth: { key: 'bluetooth', fprjId: '2041', label: 'Bluetooth connection', minimum: 0, maximum: 1, evidence: 'reverse-engineered' },
  screenLock: { key: 'screenLock', fprjId: '3041', label: 'Screen lock', minimum: 0, maximum: 1, evidence: 'reverse-engineered' },
  heartRate: { key: 'heartRate', fprjId: '0822', label: 'Heart rate', evidence: 'reverse-engineered' },
  heartRateZone: { key: 'heartRateZone', fprjId: '1022', label: 'Heart-rate zone', minimum: 1, maximum: 5, evidence: 'reverse-engineered' },
  steps: { key: 'steps', fprjId: '0821', label: 'Current step count', minimum: 0, evidence: 'reverse-engineered' },
  stepProgress: { key: 'stepProgress', fprjId: '1021', label: 'Step goal percent', minimum: 0, maximum: 100, evidence: 'reverse-engineered' },
  calories: { key: 'calories', fprjId: '0823', label: 'Active calories', minimum: 0, evidence: 'reverse-engineered' },
  calorieProgress: { key: 'calorieProgress', fprjId: '1023', label: 'Calorie goal percent', minimum: 0, maximum: 100, evidence: 'reverse-engineered' },
  standCount: { key: 'standCount', fprjId: '0824', label: 'Stand count', minimum: 0, evidence: 'reverse-engineered' },
  stress: { key: 'stress', fprjId: '0826', label: 'Stress', minimum: 0, maximum: 100, evidence: 'reverse-engineered' },
  sleepScore: { key: 'sleepScore', fprjId: '0828', label: 'Sleep score', minimum: 0, maximum: 100, evidence: 'reverse-engineered' },
}

// Long FPRJ source IDs are "<modifier><base>": m0tral's compiler (FaceItemDataSrc.Parse) adds the
// modifier to the last four hex digits, e.g. 40009031 (°F) -> 0x4000 + 0x9031 = D031 and
// 1000911 (hour high digit) -> 0x0100 + 0x0911 = 0A11, which matches the table above.
export function normalizeDataSource(source: string): string {
  const hex = source.replace(/[^0-9a-f]/gi, '').toUpperCase()
  if (hex.length <= 4) return hex
  const sum = parseInt(hex.slice(-4), 16) + parseInt(hex.slice(0, -4), 16)
  if (sum > 0xffff) throw new Error(`Data source ${source} does not fold into 16 bits`)
  return sum.toString(16).toUpperCase().padStart(4, '0')
}

export const WEATHER_CONDITIONS: Record<number, string> = {
  0: 'Clear',
  1: 'Cloudy',
  2: 'Overcast',
  3: 'Shower',
  4: 'Thundershower',
  5: 'Thundershower with hail',
  6: 'Sleet',
  7: 'Light rain',
  8: 'Moderate rain',
  9: 'Heavy rain',
  10: 'Storm',
  11: 'Heavy storm',
  12: 'Severe storm',
  13: 'Snow flurry',
  14: 'Light snow',
  15: 'Moderate snow',
  16: 'Heavy snow',
  17: 'Snowstorm',
  18: 'Foggy',
  19: 'Ice rain',
  20: 'Duststorm',
  21: 'Light to moderate rain',
  22: 'Moderate to heavy rain',
  23: 'Heavy rain to storm',
  24: 'Storm to heavy storm',
  25: 'Heavy to severe storm',
  26: 'Light to moderate snow',
  27: 'Moderate to heavy snow',
  28: 'Heavy snow to snowstorm',
  29: 'Dust',
  30: 'Sand',
  31: 'Sandstorm',
  32: 'Dense fog',
  33: 'Snow',
  49: 'Severe fog',
  53: 'Haze',
  54: 'Moderate haze',
  55: 'Heavy haze',
  56: 'Severe haze',
  57: 'Heavy fog',
  58: 'Super severe fog',
  99: 'No data',
  301: 'Rain',
}