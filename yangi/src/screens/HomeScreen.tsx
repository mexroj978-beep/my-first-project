import React, { useEffect, useRef } from 'react';
import { Animated, Pressable, StyleSheet, Text, View } from 'react-native';
import { CompositeScreenProps } from '@react-navigation/native';
import { BottomTabScreenProps } from '@react-navigation/bottom-tabs';
import { NativeStackScreenProps } from '@react-navigation/native-stack';
import { Button } from '../components/Button';
import { Screen } from '../components/Screen';
import { useApp } from '../context/AppContext';
import { MainTabParamList, RootStackParamList } from '../navigation/types';
import { colors, radii, spacing } from '../theme';

type Props = CompositeScreenProps<
  BottomTabScreenProps<MainTabParamList, 'Home'>,
  NativeStackScreenProps<RootStackParamList>
>;

function urgencyLabel(u: string) {
  if (u === 'critical') return 'Kritik';
  if (u === 'urgent') return 'Shoshilinch';
  return 'Oddiy';
}

export function HomeScreen({ navigation }: Props) {
  const { user, requests, toggleAvailability } = useApp();
  const fade = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    Animated.timing(fade, { toValue: 1, duration: 500, useNativeDriver: true }).start();
  }, [fade]);

  const open = requests.filter((r) => r.status === 'open' || r.status === 'matched');

  return (
    <Screen scroll>
      <Animated.View style={{ opacity: fade }}>
        <Text style={styles.hello}>Assalomu alaykum,</Text>
        <Text style={styles.name}>{user?.name || 'Foydalanuvchi'}</Text>
        <Text style={styles.meta}>
          {user?.role === 'donor'
            ? `${user.bloodType} · ${user.city}`
            : `${user?.city} · ${user?.plan === 'hospital_pro' ? 'Shifoxona Pro' : 'Asosiy'}`}
        </Text>

        <View style={styles.actions}>
          {(user?.role === 'patient' || user?.role === 'hospital') && (
            <Button
              title="Qon so‘rovi yaratish"
              onPress={() => navigation.navigate('CreateRequest')}
            />
          )}
          {user?.role === 'donor' && (
            <Button
              title={user.available ? 'Hozir band qilish' : 'Mavjudlikni yoqish'}
              variant={user.available ? 'secondary' : 'primary'}
              onPress={toggleAvailability}
            />
          )}
          <Button
            title="Tezlashtirish / tariflar"
            variant="ghost"
            onPress={() => navigation.navigate('Pricing')}
          />
        </View>

        <Text style={styles.section}>Faol so‘rovlar</Text>
        {open.length === 0 ? (
          <View style={styles.empty}>
            <Text style={styles.emptyText}>Hozircha ochiq so‘rov yo‘q.</Text>
          </View>
        ) : (
          open.map((r) => (
            <Pressable
              key={r.id}
              style={styles.card}
              onPress={() => navigation.navigate('Matches', { requestId: r.id })}
            >
              <View style={styles.cardTop}>
                <Text style={styles.blood}>{r.bloodType}</Text>
                <Text style={[styles.urgency, r.urgency === 'critical' && styles.critical]}>
                  {urgencyLabel(r.urgency)}
                  {r.boosted ? ' · Boost' : ''}
                </Text>
              </View>
              <Text style={styles.hospital}>{r.hospitalName}</Text>
              <Text style={styles.note}>
                {r.units} birlik · {r.city} · {r.matchedDonorIds.length} donor xabardor
              </Text>
            </Pressable>
          ))
        )}
      </Animated.View>
    </Screen>
  );
}

const styles = StyleSheet.create({
  hello: {
    marginTop: spacing.lg,
    color: colors.inkMuted,
    fontSize: 15,
  },
  name: {
    fontSize: 30,
    fontWeight: '800',
    color: colors.ink,
  },
  meta: {
    marginTop: 4,
    marginBottom: spacing.lg,
    color: colors.trust,
    fontWeight: '600',
  },
  actions: { gap: spacing.sm, marginBottom: spacing.xl },
  section: {
    fontSize: 18,
    fontWeight: '800',
    color: colors.ink,
    marginBottom: spacing.sm,
  },
  empty: {
    backgroundColor: colors.mist,
    borderRadius: radii.md,
    padding: spacing.lg,
  },
  emptyText: { color: colors.inkMuted },
  card: {
    backgroundColor: colors.white,
    borderRadius: radii.lg,
    padding: spacing.md,
    marginBottom: spacing.sm,
    borderWidth: 1,
    borderColor: colors.line,
  },
  cardTop: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  blood: {
    fontSize: 24,
    fontWeight: '800',
    color: colors.blood,
  },
  urgency: {
    color: colors.urgency,
    fontWeight: '700',
  },
  critical: {
    color: colors.blood,
  },
  hospital: {
    marginTop: 6,
    fontSize: 16,
    fontWeight: '700',
    color: colors.ink,
  },
  note: {
    marginTop: 4,
    color: colors.inkMuted,
  },
});
