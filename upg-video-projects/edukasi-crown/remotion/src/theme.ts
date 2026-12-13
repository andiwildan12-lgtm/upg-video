// theme.ts: satu sumber warna/gerak. Warna & huruf dari brand style guide UPG (aturan-berlaku.md).
import { Easing } from "remotion";

export const theme = {
  colors: {
    bg: "#FFF7EF", // krem UPG
    bgAlt: "#FBEBDD",
    primary: "#FA7209", // oranye UPG (hero, maks. 1 elemen per frame)
    primaryDark: "#CF6515",
    ink: "#2A2A2A",
    paper: "#FFFDF7",
    tape: "rgba(236,224,196,.92)",
    stabilo: "rgba(250,114,9,.47)",
    // isi 3D
    enamel: "#FBF4E6",
    gum: "#E9707E",
    pulpSehat: "#D9485A",
    pulpRadang: "#D11A22",
    pulpKosong: "#F3E6D6",
    obat: "#3E9BD8",
    isi: "#F0782A",
    karies: "#4A2E1F",
    logam: "#B8C0C8",
    dam: "#2F7A6C",
  },
  fonts: { display: "Nunito", mono: "Courier Prime" },
  ease: {
    out: Easing.bezier(0.16, 1, 0.3, 1),
    inOut: Easing.bezier(0.83, 0, 0.17, 1),
    in: Easing.bezier(0.7, 0, 0.84, 0),
  },
  spring: {
    snappy: { damping: 14, stiffness: 160, mass: 0.6 },
    smooth: { damping: 20, stiffness: 90, mass: 1 },
    bouncy: { damping: 11, stiffness: 170, mass: 0.7 },
  },
} as const;
