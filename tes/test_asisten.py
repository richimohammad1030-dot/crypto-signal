"""Uji asisten saham: isian yang ditolak, batas panjang, riwayat, dan aturan yang wajib ada. Memakai Node; dilewati bila Node tidak ada."""
import json, os, shutil, subprocess, tempfile, unittest
AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@unittest.skipUnless(shutil.which("node"), "Node tidak tersedia")
class Asisten(unittest.TestCase):
    def jalankan(self, kode):
        with tempfile.TemporaryDirectory() as T:
            shutil.copy(os.path.join(AKAR, "functions/api/tanya.js"), os.path.join(T, "tanya.mjs"))
            open(os.path.join(T, "u.mjs"), "w").write('import * as A from "./tanya.mjs";const o=await(async()=>{' + kode + '})();console.log(JSON.stringify(o));')
            return json.loads(subprocess.run(["node", os.path.join(T, "u.mjs")], capture_output=True, text=True, check=True, timeout=30).stdout.strip().splitlines()[-1])

    def test_isian(self):
        k, svg, besar, ok = self.jalankan('return[A.susun({}),A.susun({tanya:"a",gambar:"data:image/svg+xml;base64,AAAA"}),A.susun({tanya:"a",gambar:"data:image/png;base64,"+"A".repeat(1500000)}),A.susun({tanya:"x".repeat(9999),konteks:"k".repeat(99999),gambar:"data:image/png;base64,AAAA",lalu:Array(9).fill({p:"p",j:"j"})})]')
        for x in (k, svg, besar): self.assertIn("salah", x)
        p = ok["pesan"]; self.assertEqual(p[0]["role"], "system"); self.assertEqual(len(p), 1 + 8 + 1)
        self.assertLess(len(p[-1]["content"][0]["text"]), 15800); self.assertEqual(p[-1]["content"][1]["type"], "image_url")

    def test_asal_dan_mati(self):
        a = self.jalankan('const R=o=>new Request("https://x/api/tanya",{method:"POST",headers:{origin:o},body:JSON.stringify({tanya:"a"})}),h=[];for(const o of["https://jahat.com","https://mytradepro.pages.dev.jahat.com","https://desain-baru.mytradepro.pages.dev"])h.push((await A.onRequestPost({request:R(o),env:{}})).status);return h')
        self.assertEqual(a, [403, 403, 503])

    def test_aturan(self):
        t = self.jalankan("return A.ATURAN")
        for x in ("Jangan pernah menyuruh membeli", "Hanya dari gambar chart", "Angka fundamental hanya boleh berasal dari DATA SITUS"): self.assertIn(x, t)


if __name__ == "__main__":
    unittest.main()
