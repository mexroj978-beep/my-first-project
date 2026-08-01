import React, { useState } from 'react';
import { Alert, Pressable, StyleSheet, Text, TextInput, View } from 'react-native';
import { NativeStackScreenProps } from '@react-navigation/native-stack';
import { BloodTypePicker } from '../components/BloodTypePicker';
import { Button } from '../components/Button';
import { Screen } from '../components/Screen';
import { useApp } from '../context/AppContext';
import { RootStackParamList } from '../navigation/types';
import { BloodType } from '../types';
import { colors, radii, spacing } from '../theme';

type Props = NativeStackScreenProps<RootStackParamList, 'CreateRequest'>;

export function CreateRequestScreen({ navigation }: Props) {
  const { user, createRequest } = useApp();
  const [bloodType, setBloodType] = useState<BloodType>('O-');
  const [units, setUnits] = useState('2');
  const [hospital, setHospital] = useState(user?.role === 'hospital' ? user.name : '');
  const [note, setNote] = useState('');
  const [urgency, setUrgency] = useState<'normal' | 'urgent' | 'critical'>('urgent');
  const [boost, setBoost] = useState(false);
  const [loading, setLoading] = useState(false);

  const onSubmit = async () => {
    if (!hospital.trim()) {
      Alert.alert('Shifoxona', 'Shifoxona yoki joy nomini kiriting');
      return;
    }
    setLoading(true);
    try {
      const { request, matches } = await createRequest({
        bloodType,
        units: Number(units) || 1,
        hospitalName: hospital.trim(),
        city: user?.city || 'Toshkent',
        lat: user?.lat || 41.2995,
        lng: user?.lng || 69.2401,
        urgency,
        boosted: boost,
        radiusKm: boost ? 50 : user?.plan === 'hospital_pro' ? 40 : 15,
        note: note.trim(),
      });
      Alert.alert(
        'So‘rov yuborildi',
        `${matches.length} ta mos donor topildi. Ularga avtomatik xabar ketdi.`,
      );
      navigation.replace('Matches', { requestId: request.id });
    } catch (e) {
      Alert.alert('Xato', e instanceof Error ? e.message : 'So‘rov yaratilmadi');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Screen scroll>
      <Text style={styles.title}>Yangi qon so‘rovi</Text>
      <Text style={styles.sub}>Mos donorlar geolokatsiya va qon guruhi bo‘yicha tanlanadi.</Text>

      <Text style={styles.label}>Kerakli qon guruhi</Text>
      <BloodTypePicker value={bloodType} onChange={setBloodType} />

      <Text style={[styles.label, { marginTop: spacing.lg }]}>Miqdor (birlik)</Text>
      <TextInput
        value={units}
        onChangeText={setUnits}
        keyboardType="number-pad"
        style={styles.input}
      />

      <Text style={styles.label}>Shifoxona / manzil</Text>
      <TextInput
        value={hospital}
        onChangeText={setHospital}
        placeholder="Masalan: RShTYM"
        placeholderTextColor={colors.inkMuted}
        style={styles.input}
      />

      <Text style={styles.label}>Izoh</Text>
      <TextInput
        value={note}
        onChangeText={setNote}
        placeholder="Qisqa izoh (ixtiyoriy)"
        placeholderTextColor={colors.inkMuted}
        style={[styles.input, { minHeight: 80 }]}
        multiline
      />

      <Text style={styles.label}>Shoshilinchlik</Text>
      <View style={styles.row}>
        {(['normal', 'urgent', 'critical'] as const).map((u) => (
          <Pressable
            key={u}
            onPress={() => setUrgency(u)}
            style={[styles.chip, urgency === u && styles.chipActive]}
          >
            <Text style={[styles.chipText, urgency === u && styles.chipTextActive]}>
              {u === 'normal' ? 'Oddiy' : u === 'urgent' ? 'Shoshilinch' : 'Kritik'}
            </Text>
          </Pressable>
        ))}
      </View>

      <Pressable
        onPress={() => setBoost((v) => !v)}
        style={[styles.boost, boost && styles.boostOn]}
      >
        <Text style={styles.boostTitle}>Tezlashtirish — 45 000 so‘m</Text>
        <Text style={styles.boostSub}>50 km radius + ko‘proq SMS xabarlar</Text>
      </Pressable>

      <Button title="Donorlarga yuborish" onPress={onSubmit} loading={loading} />
    </Screen>
  );
}

const styles = StyleSheet.create({
  title: {
    marginTop: spacing.lg,
    fontSize: 28,
    fontWeight: '800',
    color: colors.ink,
  },
  sub: {
    marginTop: 6,
    marginBottom: spacing.lg,
    color: colors.inkMuted,
    lineHeight: 22,
  },
  label: {
    marginBottom: spacing.sm,
    fontWeight: '700',
    color: colors.ink,
  },
  input: {
    backgroundColor: colors.white,
    borderRadius: radii.md,
    borderWidth: 1,
    borderColor: colors.line,
    paddingHorizontal: spacing.md,
    paddingVertical: 14,
    fontSize: 16,
    marginBottom: spacing.md,
    color: colors.ink,
  },
  row: { flexDirection: 'row', gap: 8, marginBottom: spacing.lg },
  chip: {
    flex: 1,
    paddingVertical: 12,
    borderRadius: radii.sm,
    backgroundColor: colors.white,
    borderWidth: 1,
    borderColor: colors.line,
    alignItems: 'center',
  },
  chipActive: { backgroundColor: colors.blood, borderColor: colors.blood },
  chipText: { fontWeight: '700', color: colors.ink, fontSize: 12 },
  chipTextActive: { color: colors.white },
  boost: {
    backgroundColor: colors.paperWarm,
    borderRadius: radii.md,
    padding: spacing.md,
    marginBottom: spacing.lg,
    borderWidth: 1,
    borderColor: colors.line,
  },
  boostOn: {
    borderColor: colors.gold,
    backgroundColor: '#FFF8E8',
  },
  boostTitle: { fontWeight: '800', color: colors.ink, fontSize: 16 },
  boostSub: { marginTop: 4, color: colors.inkMuted },
});
