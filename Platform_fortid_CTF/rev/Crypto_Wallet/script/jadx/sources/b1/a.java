package b1;

import Z0.g;
import Z0.h;
import Z0.i;
import f1.k;
import f1.v;

/* JADX INFO: loaded from: classes.dex */
public final class a extends Z0.c implements e {
    public final /* synthetic */ int g = 0;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public f1.e f1606h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public Object f1607i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public Object f1608j;

    public /* synthetic */ a() {
    }

    /* JADX WARN: Code duplicated, block: B:17:0x0066  */
    /* JADX WARN: Code duplicated, block: B:19:0x006f  */
    /* JADX WARN: Code duplicated, block: B:21:0x0072  */
    /* JADX WARN: Code duplicated, block: B:35:0x00d8  */
    /* JADX WARN: Code duplicated, block: B:37:0x00e1  */
    /* JADX WARN: Code duplicated, block: B:39:0x00e4  */
    /* JADX WARN: Code duplicated, block: B:43:0x00f9  */
    @Override // Z0.c
    public final Z0.e a() {
        byte[] bArr;
        int iG;
        byte[] byteArray;
        byte[] bArr2;
        h hVar;
        byte[] bArr3;
        byte[] bArr4;
        int iG2;
        byte[] byteArray2;
        byte[] bArr5;
        switch (this.g) {
            case 0:
                Z0.a aVar = new Z0.a(3);
                boolean zC = ((Z0.d) this.f1608j).c(e.f1617a);
                f1.e eVar = this.f1606h;
                if (!zC) {
                    if (((Z0.d) this.f1608j).c(e.b)) {
                        v vVar = eVar.b;
                        int iG3 = (vVar.g() + 7) / 8;
                        byte[] byteArray3 = vVar.w().toByteArray();
                        if (iG3 < byteArray3.length) {
                            bArr = new byte[iG3];
                            System.arraycopy(byteArray3, byteArray3.length - iG3, bArr, 0, iG3);
                        } else {
                            if (iG3 > byteArray3.length) {
                                bArr = new byte[iG3];
                                System.arraycopy(byteArray3, 0, bArr, iG3 - byteArray3.length, byteArray3.length);
                            }
                            aVar.a(new h(byteArray3));
                            v vVar2 = eVar.f2334c;
                            iG = (vVar2.g() + 7) / 8;
                            byteArray = vVar2.w().toByteArray();
                            if (iG < byteArray.length) {
                                bArr2 = new byte[iG];
                                System.arraycopy(byteArray, byteArray.length - iG, bArr2, 0, iG);
                            } else {
                                if (iG > byteArray.length) {
                                    bArr2 = new byte[iG];
                                    System.arraycopy(byteArray, 0, bArr2, iG - byteArray.length, byteArray.length);
                                }
                                hVar = new h(byteArray);
                            }
                            byteArray = bArr2;
                            hVar = new h(byteArray);
                        }
                        byteArray3 = bArr;
                        aVar.a(new h(byteArray3));
                        v vVar3 = eVar.f2334c;
                        iG = (vVar3.g() + 7) / 8;
                        byteArray = vVar3.w().toByteArray();
                        if (iG < byteArray.length) {
                            bArr2 = new byte[iG];
                            System.arraycopy(byteArray, byteArray.length - iG, bArr2, 0, iG);
                        } else {
                            if (iG > byteArray.length) {
                                bArr2 = new byte[iG];
                                System.arraycopy(byteArray, 0, bArr2, iG - byteArray.length, byteArray.length);
                            }
                            hVar = new h(byteArray);
                        }
                        byteArray = bArr2;
                        hVar = new h(byteArray);
                    }
                    bArr3 = (byte[]) this.f1607i;
                    if (bArr3 != null) {
                        aVar.a(new g(bArr3));
                    }
                    return new i(aVar);
                }
                v vVar4 = eVar.b;
                int iG4 = (vVar4.g() + 7) / 8;
                byte[] byteArray4 = vVar4.w().toByteArray();
                if (iG4 < byteArray4.length) {
                    bArr4 = new byte[iG4];
                    System.arraycopy(byteArray4, byteArray4.length - iG4, bArr4, 0, iG4);
                } else {
                    if (iG4 > byteArray4.length) {
                        bArr4 = new byte[iG4];
                        System.arraycopy(byteArray4, 0, bArr4, iG4 - byteArray4.length, byteArray4.length);
                    }
                    aVar.a(new h(byteArray4));
                    v vVar5 = eVar.f2334c;
                    iG2 = (vVar5.g() + 7) / 8;
                    byteArray2 = vVar5.w().toByteArray();
                    if (iG2 < byteArray2.length) {
                        bArr5 = new byte[iG2];
                        System.arraycopy(byteArray2, byteArray2.length - iG2, bArr5, 0, iG2);
                    } else {
                        if (iG2 > byteArray2.length) {
                            bArr5 = new byte[iG2];
                            System.arraycopy(byteArray2, 0, bArr5, iG2 - byteArray2.length, byteArray2.length);
                        }
                        hVar = new h(byteArray2);
                    }
                    byteArray2 = bArr5;
                    hVar = new h(byteArray2);
                }
                byteArray4 = bArr4;
                aVar.a(new h(byteArray4));
                v vVar6 = eVar.f2334c;
                iG2 = (vVar6.g() + 7) / 8;
                byteArray2 = vVar6.w().toByteArray();
                if (iG2 < byteArray2.length) {
                    bArr5 = new byte[iG2];
                    System.arraycopy(byteArray2, byteArray2.length - iG2, bArr5, 0, iG2);
                } else {
                    if (iG2 > byteArray2.length) {
                        bArr5 = new byte[iG2];
                        System.arraycopy(byteArray2, 0, bArr5, iG2 - byteArray2.length, byteArray2.length);
                    }
                    hVar = new h(byteArray2);
                }
                byteArray2 = bArr5;
                hVar = new h(byteArray2);
                aVar.a(hVar);
                bArr3 = (byte[]) this.f1607i;
                if (bArr3 != null) {
                    aVar.a(new g(bArr3));
                }
                return new i(aVar);
            default:
                return (h) this.f1607i;
        }
    }

    public synchronized k b() {
        try {
            if (((k) this.f1608j) == null) {
                this.f1608j = this.f1606h.e(((h) this.f1607i).g).l();
            }
        } catch (Throwable th) {
            throw th;
        }
        return (k) this.f1608j;
    }

    public a(f1.e eVar, byte[] bArr) {
        this.f1606h = eVar;
        this.f1607i = new h(P.e.i(bArr));
    }
}
