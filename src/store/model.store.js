import { create } from 'zustand'

export const useModelStore = create((set) => ({
    gender: 'female',
    updateGender: (value) => set({ gender: value }),
}))
