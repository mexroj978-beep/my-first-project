import React, { useState } from 'react';
import { Alert, Pressable, StyleSheet, Text, TextInput, View } from 'react-native';
import { NativeStackScreenProps } from '@react-navigation/native-stack';
import { BloodTypePicker } from '../components/BloodTypePicker';
import { Button } from '../components/Button';
import { Screen } from '../components/Screen';
import { useApp } from '../context/AppContext';
import { CITIES } from '../data/mock';
import { RootStackParamList } from '../navigation/types';
import { BloodType, UserRole } from '../types';
import { colors, radii, spacing } from '../theme';

type Props = NativeStackScreenProps<RootStackParamList, 'RoleSetup'>;

const ROLES: { id: UserRole; title: string; desc: string }[] = [
  { id: 'donor', title: 'Donor', desc: 'Qon topshiraman, so‘rovlarga javob beraman' },
  { id: 'patient', title: 'Bemor / qarindosh', desc: 'Qon kerak — mos donorlarni topaman' },
  { id: 'hospital', title: 'Shifoxona', desc: 'Klinikadan so‘rov yuboraman (Pro tarif)' },
];

export function RoleSetupScreen({ navigation }: Props) {
  const { completeProfile } = useApp();
  const [name, setName] = useState('');
  const [role, setRole] = useState<UserRole>('donor');
  const [bloodType, setBloodType] = useState<BloodType>('O+');
  const [cityIndex, setCityIndex] = useState(0);
  const [loading, setLoading] = useState(false);

  const onSave = async () => {
    if (!name.trim()) {
      Alert.alert('Ism', 'Ismingizni kiriting');
      return;
    }
    const city = CITIES[cityIndex];
    setLoading(true);
    try {
      await completeProfile({
        name: name.trim(),
        role,
        bloodType: role === 'donor' ? bloodType : undefined,
        city: city.name,
        lat: city.lat,
        lng: city.lng,
      });
      navigation.replace('Main');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Screen scroll>
      <Text style={styles.kicker}>Profil</Text>
      <Text style={styles.title}>Kim sifatida qo‘shilasiz?</Text>

      <TextInput
        value={name}
        onChangeText={setName}
        placeholder="Ism familiya / klinika nomi"
        placeholderTextColor={colors.inkMuted}
        style={styles.input}
      />

      <View style={styles.roles}>
        {ROLES.map((r) => (
          <Pressable
            key={r.id}
            onPress={() => setRole(r.id)}
            style={[styles.role, role === r.id && styles.roleActive]}
          >
            <Text style={[styles.roleTitle, role === r.id && styles.roleTitleActive]}>{r.title}</Text>
            <Text style={styles.roleDesc}>{r.desc}</Text>
          </Pressable>
        ))}
      </View>

      {role === 'donor' ? (
        <View style={{ marginBottom: spacing.lg }}>
          <Text style={styles.label}>Qon guruhingiz</Text>
          <BloodTypePicker value={bloodType} onChange={setBloodType} />
        </View>
      ) : null}

      <Text style={styles.label}>Shahar</Text>
      <View style={styles.cities}>
        {CITIES.map((c, i) => (
          <Pressable
            key={c.name}
            onPress={() => setCityIndex(i)}
            style={[styles.city, cityIndex === i && styles.cityActive]}
          >
            <Text style={[styles.cityText, cityIndex === i && styles.cityTextActive]}>{c.name}</Text>
          </Pressable>
        ))}
      </View>

      <Button title="Davom etish" onPress={onSave} loading={loading} />
    </Screen>
  );
}

const styles = StyleSheet.create({
  kicker: {
    marginTop: spacing.xl,
    color: colors.trust,
    fontWeight: '700',
  },
  title: {
    marginTop: spacing.sm,
    marginBottom: spacing.lg,
    fontSize: 28,
    fontWeight: '800',
    color: colors.ink,
  },
  input: {
    backgroundColor: colors.white,
    borderRadius: radii.md,
    borderWidth: 1,
    borderColor: colors.line,
    paddingHorizontal: spacing.md,
    paddingVertical: 16,
    fontSize: 16,
    marginBottom: spacing.lg,
    color: colors.ink,
  },
  roles: { gap: spacing.sm, marginBottom: spacing.lg },
  role: {
    backgroundColor: colors.white,
    borderRadius: radii.md,
    padding: spacing.md,
    borderWidth: 1,
    borderColor: colors.line,
  },
  roleActive: {
    borderColor: colors.blood,
    backgroundColor: '#FFF7F8',
  },
  roleTitle: { fontSize: 17, fontWeight: '800', color: colors.ink },
  roleTitleActive: { color: colors.blood },
  roleDesc: { marginTop: 4, color: colors.inkMuted },
  label: {
    marginBottom: spacing.sm,
    fontWeight: '700',
    color: colors.ink,
  },
  cities: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 8,
    marginBottom: spacing.xl,
  },
  city: {
    paddingHorizontal: 12,
    paddingVertical: 10,
    borderRadius: radii.sm,
    backgroundColor: colors.white,
    borderWidth: 1,
    borderColor: colors.line,
  },
  cityActive: {
    backgroundColor: colors.trust,
    borderColor: colors.trust,
  },
  cityText: { color: colors.ink, fontWeight: '600' },
  cityTextActive: { color: colors.white },
});
