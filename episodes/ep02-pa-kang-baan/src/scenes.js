        // video-1 timeline (Athens sketch EP.02). C[n] = cut where scene n+1 starts; P(n) = [start, end] of phrase n; W/T(n, "word") = spoken time.
        const C = [@CUTS];
        const DUR = @DUR;
        const NS = @NSCENES;
        const P = (n) => PH[n - 1];
        const fw = (n, w, fb) => T(n, w) ?? fb;
        for (let n = 1; n <= NS; n++) pushIn(n, Math.max(0, C[n - 1] - 0.4), Math.min(DUR, C[n] + 0.4), 1.05);
        tl.set(inner(1), { opacity: 1 }, 0);

        // torn-paper boil: every torn sticker/card swaps edge frames at 8 fps
        for (let k = 0; k < DUR * 8; k++) tl.set("#root", { attr: { "data-f": k % 3 } }, k / 8);

        // ---------- host (.pz pose layers) ----------
        function hIn(n, t, end) {
          const h = S(n).querySelector(".host"), pz = h.querySelectorAll(".pz"), br = h.querySelector(".br");
          tl.set(pz[0], { opacity: 1 }, t);
          tl.fromTo(h, { y: 90, scale: 0.94, rotation: -2 }, { y: 0, scale: 1, rotation: 0, duration: 0.34, ease: "back.out(1.7)", immediateRender: false }, t);
          const reps = Math.max(1, Math.floor((end - t - 0.35) / 1.1));
          tl.fromTo(br, { scale: 1, rotation: 0 }, { scale: 1.015, rotation: 0.6, duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: reps - 1, immediateRender: false }, t + 0.35);
          cue(t, "paper", 0.7);
        }
        function hPose(n, idx, t, sound = "flick") {
          const h = S(n).querySelector(".host");
          h.querySelectorAll(".pz").forEach((p, i) => tl.set(p, { opacity: i === idx ? 1 : 0 }, t));
          tl.fromTo(h, { y: 40, scale: 0.95 }, { y: 0, scale: 1, duration: 0.24, ease: "back.out(2.2)", immediateRender: false }, t);
          if (sound) cue(t, sound, 0.8);
        }
        function swap(a, b, t) { blurOut(a, t - 0.12, 0.16); tl.set(b, { opacity: 1 }, t); }
        function card(sel, t, sound = "paper", g = 0.9) { show(sel, t, 0.3, { y: 70, scale: 0.85 }, sound, g); }
        function sv(sel, t, d = 0.35, sound = "pencil") { tl.set(sel, { opacity: 1 }, t); draw(sel, t, d, sound); }
        function count(sel, t, d, to, fmt = (v) => v.toLocaleString("en-US")) {
          const N = 14; for (let i = 0; i <= N; i++) tl.set(sel, { textContent: fmt(Math.round(to * Math.pow(i / N, 0.6))) }, t + d * i / N);
          cue(t, "tick", 0.7); cue(t + d, "stampsoft", 0.8);
        }

        // ---------- sketch transitions ----------
        const tSmudge = (n, cut) => { tBlur(n, cut); cue(cut - 0.16, "shh", 0.5); };
        const tPage = (n, cut) => tSlide(n, cut);
        function tPencil(n, cut) {  // new page appears as a rough pencil pass, then settles
          tl.set(inner(n), { opacity: 1 }, cut); tl.set(inner(n - 1), { opacity: 0 }, cut);
          tl.fromTo(inner(n), { filter: "grayscale(1) contrast(1.8) brightness(1.25)", scale: 1.04 }, { filter: "grayscale(0) contrast(1) brightness(1)", scale: 1, duration: 0.34, ease: "power2.out", immediateRender: false }, cut);
          cue(cut - 0.05, "pencil", 0.9);
        }
        function tErase(n, cut) {  // eraser wipe left to right
          tl.set(inner(n), { opacity: 1 }, cut - 0.18);
          tl.fromTo(inner(n), { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.36, ease: "power2.inOut", immediateRender: false }, cut - 0.18);
          tl.set(inner(n), { clipPath: "none" }, cut + 0.19); tl.set(inner(n - 1), { opacity: 0 }, cut + 0.19);
          cue(cut - 0.18, "scratch", 0.8);
        }
        function tInk(n, cut) {  // sepia ink dip
          tl.fromTo("#sepia", { opacity: 0 }, { opacity: 0.9, duration: 0.18, ease: "power2.in", immediateRender: false }, cut - 0.18);
          tl.to("#sepia", { opacity: 0, duration: 0.32, ease: "power2.out" }, cut);
          tl.set(inner(n), { opacity: 1 }, cut); tl.set(inner(n - 1), { opacity: 0 }, cut);
          cue(cut - 0.18, "whoosh-low", 0.7);
        }
        function tSlow(n, cut) {
          tl.fromTo(inner(n), { opacity: 0, filter: "blur(14px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.6, ease: "power1.out", immediateRender: false }, cut - 0.3);
          tl.to(inner(n - 1), { opacity: 0, duration: 0.5, ease: "power1.in" }, cut - 0.3);
          cue(cut - 0.3, "shh", 0.6);
        }
        function tFlash(n, cut) { flash(cut - 0.04, 0.8); tl.set(inner(n), { opacity: 1 }, cut); tl.set(inner(n - 1), { opacity: 0 }, cut); }
        const TR = { 2: tPage, 3: tSmudge, 4: tPencil, 5: tErase, 6: tPage, 7: tFlash, 8: tSmudge, 9: tSlow, 10: tInk, 11: tPencil, 12: tErase, 13: tPage, 14: tSmudge, 15: tPencil };
        for (let n = 2; n <= NS; n++) TR[n](n, C[n - 1]);

        const TY = (n) => typeIn("#" + sid(n), "tick");

        // 01 hook
        TY(1); tl.fromTo("#s01-rule", { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: "power2.out", immediateRender: false }, 0.1);
        hIn(1, 0.0, C[1]); card("#s01-c", 0.5, "slap"); sv("#s01-q", fw(2, "ก่อนเราอีก", P(2)[0]), 0.35, "scratch"); shake(cam(1), P(2)[0] + 0.3, 6);
        // 02 aunt asks
        TY(2); hIn(2, C[1] + 0.05, C[2]);
        card("#s02-c", P(4)[0] - 0.05, "slap");
        show("#s02-b1", P(4)[0] + 0.5, 0.26, { y: 30, scale: 0.6 }, "pop", 0.6); show("#s02-b2", P(4)[0] + 0.9, 0.26, { y: 30, scale: 0.6 }, "pop", 0.6);
        // 03 first place again
        TY(3); hIn(3, C[2] + 0.05, C[3]);
        const t3 = fw(6, "ลูกป้า", P(6)[0]);
        swap("#s03-a", "#s03-b", t3);
        const t3b = fw(6, "ได้ที่หนึ่ง", t3 + 0.6);
        tl.set("#s03-lr", { opacity: 1 }, t3b - 0.1); draw("#s03-lr", t3b - 0.1, 0.5); card("#s03-c", t3b, "stampsoft"); hPose(3, 1, t3b + 0.1);
        // 04 Socrates hears
        TY(4); hIn(4, C[3] + 0.05, C[4]); card("#s04-id", fw(7, "โสเครตีส", P(7)[0] + 0.3));
        show("#s04-b", P(8)[0], 0.26, { y: 30, scale: 0.6 }, "pop", 0.6);
        sv("#s04-x", fw(8, "ไม่เถียง", P(8)[0] + 0.5), 0.25, "scratch");
        // 05 what is smart
        TY(5); hIn(5, C[4] + 0.05, C[5]);
        show("#s05-b", P(9)[0] + 0.6, 0.26, { y: 30, scale: 0.6 }, "pop", 0.6);
        const t5 = fw(10, "เก่ง", P(10)[0] + 0.5); sv("#s05-q", t5 + 0.05, 0.4, "scratch"); shake(cam(5), t5 + 0.15, 6);
        // 06 scores vs thinking
        TY(6); hIn(6, C[5] + 0.05, C[6]);
        card("#s06-c1", fw(11, "คะแนน", P(11)[0] + 0.5), "slap");
        card("#s06-c2", P(12)[0], "slap"); tl.set("#s06-sc", { opacity: 1 }, P(12)[0] + 0.3); draw("#s06-sc", P(12)[0] + 0.3, 0.5);
        // 07 aunt answers
        TY(7); hIn(7, C[6] + 0.05, C[7]);
        const t7 = fw(13, "ได้ที่หนึ่ง", P(13)[0] + 1.0); stamp("#s07-seal", t7, -10, cam(7)); flash(t7 + 0.16, 0.4);
        show("#s07-b", t7 + 0.6, 0.26, { y: 30, scale: 0.6 }, "pop", 0.6);
        // 08 no exams
        TY(8); hIn(8, C[7] + 0.05, C[8]); card("#s08-c", C[7] + 0.15);
        sv("#s08-x", fw(14, "ไม่มี", P(14)[0] + 1.0), 0.3, "scratch"); shake(cam(8), fw(14, "ไม่มี", P(14)[0] + 1.0) + 0.3, 6);
        // 09 silence
        TY(9); show("#s09-b", P(16)[0] + 0.2, 0.5, { scale: 0.7 }, "shh", 0.6);
        // 10 Socrates method
        TY(10); hIn(10, C[9] + 0.05, C[10]);
        const t10 = fw(17, "โสเครตีส", P(17)[0] + 1.4); stamp("#s10-seal", t10, -8, cam(10));
        // 11 not win, think
        TY(11); hIn(11, C[10] + 0.05, C[11]); card("#s11-c", C[10] + 0.15);
        sv("#s11-x", fw(18, "แพ้", P(18)[0] + 0.9), 0.25, "scratch");
        swap("#s11-a", "#s11-b", P(19)[0]); blurOut("#s11-x", P(19)[0], 0.2); blurOut("#s11-c", P(19)[0], 0.2);
        show("#s11-mg", fw(19, "หยุดคิด", P(19)[0] + 0.8), 0.3, { scale: 0.6 }, "whoosh", 0.5); hPose(11, 1, fw(19, "หยุดคิด", P(19)[0] + 0.8));
        // 12 real smart kid
        TY(12); hIn(12, C[11] + 0.05, C[12]); card("#s12-c", C[11] + 0.2);
        const t12 = fw(20, "อาจไม่ใช่", P(20)[0] + 1.6);
        swap("#s12-a", "#s12-b", t12); sv("#s12-x", fw(20, "ได้ที่หนึ่ง", t12 + 0.8), 0.25, "scratch"); hPose(12, 1, t12 + 0.1);
        // 13 ask why
        TY(13); hIn(13, C[12] + 0.05, C[13]);
        const t13 = fw(21, "ทำไม", P(21)[1] - 0.5);
        tl.set("#s13-lr", { opacity: 1 }, P(21)[0] + 0.4); draw("#s13-lr", P(21)[0] + 0.4, 0.6);
        sv("#s13-q", t13, 0.35, "scratch"); flash(t13 + 0.3, 0.3);
        // 14 ask back
        TY(14); hIn(14, C[13] + 0.05, C[14]);
        const t14 = fw(22, "ลอง", P(22)[0] + 2.0);
        show("#s14-b1", P(22)[0] + 0.6, 0.26, { y: 30, scale: 0.6 }, "pop", 0.6);
        swap("#s14-a", "#s14-b", t14);
        show("#s14-b2", t14 + 0.3, 0.26, { y: 30, scale: 0.6 }, "pop", 0.6); show("#s14-b3", t14 + 0.7, 0.26, { y: 30, scale: 0.6 }, "pop", 0.6);
        // 15 CTA
        TY(15); hIn(15, C[14] + 0.05, C[15]);
        tl.to(inner(15), { opacity: 0, duration: 0.35, ease: "power1.in" }, DUR - 0.35);
