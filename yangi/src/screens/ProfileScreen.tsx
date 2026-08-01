import React from 'react';
import { StyleSheet, Text, View } from 'react-native';
import { CompositeScreenProps } from '@react-navigation/native';
import { BottomTabScreenProps } from '@react-navigation/bottom-tabs';
import { NativeStackScreenProps } from '@react-navigation/native-stack';
import { Button } from '../components/Button';
import { Screen } from '../components/Screen';
import { useApp } from '../context/AppContext';
import { MainTabParamList, RootStackParamList } from '../navigation/types';
import { colors, radii, spacing } from '../theme';

type Props = CompositeScreenProps<
  BottomTabScreenProps<MainTabParamList, 'Profile'>,
  NativeStackScreenProps<RootStackParamList>
>;

export function ProfileScreen({ navigation }: Props) {
  const { user, logout, donors, requests } = useApp();

  return (
    <Screen scroll>
      <Text style={styles.title}>Profil</Text>
      <View style={styles.card}>
        <Text style={styles.name}>{user?.name}</Text>
        <Text style={styles.meta}>{user?.phone}</Text>
        <Text style={styles.meta}>
          Rol: {user?.role} · Tarif: {user?.plan}
        </Text>
        {user?.bloodType ? <Text style={styles.blood}>{user.bloodType}</Text> : null}
      </View>

      <View style={styles.stats}>
        <View style={styles.stat}>
          <Text style={styles.statNum}>{donors.length}</Text>
          <Text style={styles.statLabel}>Donorlar</Text>
        </View>
        <View style={styles.stat}>
          <Text style={styles.statNum}>{requests.length}</Text>
          <Text style={styles.statLabel}>So‘rovlar</Text>
        </View>
      </View>

      <Button title="Tariflar" onPress={() => navigation.navigate('Pricing')} />
      <Button
        title="Chiqish"
        variant="ghost"
        onPress={() => logout()}
        style={{ marginTop: spacing.sm }}
      />
    </Screen>
  );
}

const styles = StyleSheet.create({
  title: {
    marginTop: spacing.lg,
    marginBottom: spacing.md,
    fontSize: 28,
    fontWeight: '800',
    color: colors.ink,
  },
  card: {
    backgroundColor: colors.white,
    borderRadius: radii.lg,
    padding: spacing.lg,
    borderWidth: 1,
    borderColor: colors.line,
    marginBottom: spacing.lg,
  },
  name: { fontSize: 22, fontWeight: '800', color: colors.ink },
  meta: { marginTop: 4, color: colors.inkMuted },
  blood: {
    marginTop: spacing.sm,
    fontSize: 28,
    fontWeight: '800',
    color: colors.blood,
  },
  stats: {
    flexDirection: 'row',
    gap: spacing.sm,
    marginBottom: spacing.lg,
  },
  stat: {
    flex: 1,
    backgroundColor: colors.trustSoft,
    borderRadius: radii.md,
    padding: spacing.md,
  },
  statNum: { fontSize: 24, fontWeight: '800', color: colors.trust },
  statLabel: { color: colors.inkMuted, marginTop: 2 },
});
