import React, { useMemo } from 'react';
import { StyleSheet, Text, View } from 'react-native';
import { NativeStackScreenProps } from '@react-navigation/native-stack';
import { Button } from '../components/Button';
import { Screen } from '../components/Screen';
import { useApp } from '../context/AppContext';
import { RootStackParamList } from '../navigation/types';
import { colors, radii, spacing } from '../theme';

type Props = NativeStackScreenProps<RootStackParamList, 'Matches'>;

export function MatchesScreen({ navigation, route }: Props) {
  const { requests, getMatchesFor, applyPlan } = useApp();
  const request = requests.find((r) => r.id === route.params.requestId);
  const matches = useMemo(
    () => (request ? getMatchesFor(request) : []),
    [request, getMatchesFor],
  );

  if (!request) {
    return (
      <Screen>
        <Text style={styles.title}>So‘rov topilmadi</Text>
        <Button title="Ortga" onPress={() => navigation.goBack()} />
      </Screen>
    );
  }

  return (
    <Screen scroll>
      <Text style={styles.kicker}>Avtomatik matching</Text>
      <Text style={styles.title}>
        {request.bloodType} · {matches.length} donor
      </Text>
      <Text style={styles.sub}>
        {request.hospitalName} · radius {request.radiusKm} km
        {request.boosted ? ' · Boost yoqilgan' : ''}
      </Text>

      {!request.boosted ? (
        <Button
          title="Tezlashtirish (45 000 so‘m)"
          variant="danger"
          onPress={async () => {
            await applyPlan('boost', request.id);
          }}
          style={{ marginBottom: spacing.md }}
        />
      ) : null}

      {matches.map((m) => (
        <View key={m.donor.id} style={styles.card}>
          <View style={styles.row}>
            <Text style={styles.name}>{m.donor.name}</Text>
            <Text style={styles.blood}>{m.donor.bloodType}</Text>
          </View>
          <Text style={styles.meta}>
            {m.distanceKm.toFixed(1)} km · {m.donor.city}
            {m.donor.plan === 'donor_plus' ? ' · Plus' : ''}
          </Text>
          <Text style={styles.sms}>SMS / push xabar yuborildi</Text>
        </View>
      ))}

      {matches.length === 0 ? (
        <View style={styles.empty}>
          <Text style={styles.emptyText}>
            Hozircha mos donor yo‘q. Radiusni kengaytirish uchun Tezlashtirishni yoqing.
          </Text>
        </View>
      ) : null}
    </Screen>
  );
}

const styles = StyleSheet.create({
  kicker: {
    marginTop: spacing.lg,
    color: colors.trust,
    fontWeight: '700',
  },
  title: {
    fontSize: 28,
    fontWeight: '800',
    color: colors.ink,
    marginTop: 4,
  },
  sub: {
    marginTop: 6,
    marginBottom: spacing.lg,
    color: colors.inkMuted,
  },
  card: {
    backgroundColor: colors.white,
    borderRadius: radii.md,
    padding: spacing.md,
    marginBottom: spacing.sm,
    borderWidth: 1,
    borderColor: colors.line,
  },
  row: { flexDirection: 'row', justifyContent: 'space-between' },
  name: { fontSize: 16, fontWeight: '700', color: colors.ink },
  blood: { fontSize: 18, fontWeight: '800', color: colors.blood },
  meta: { marginTop: 4, color: colors.inkMuted },
  sms: { marginTop: 8, color: colors.trust, fontWeight: '600', fontSize: 13 },
  empty: {
    backgroundColor: colors.mist,
    borderRadius: radii.md,
    padding: spacing.lg,
  },
  emptyText: { color: colors.inkMuted, lineHeight: 22 },
});
