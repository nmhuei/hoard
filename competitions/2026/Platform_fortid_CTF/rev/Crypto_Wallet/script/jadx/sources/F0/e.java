package F0;

import android.content.Context;
import android.content.pm.PackageManager;
import android.content.pm.Signature;
import android.content.res.TypedArray;
import android.graphics.Path;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.text.Editable;
import android.text.Selection;
import android.util.Log;
import android.view.View;
import java.io.Serializable;
import java.util.WeakHashMap;
import p011i.x;

/* JADX INFO: loaded from: classes.dex */
public class e implements X.f, x {
    public static e b;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f90a;

    public e() {
        this.f90a = 24;
        new WeakHashMap();
    }

    public static e b(Context context, int i2) {
        A.a.i(i2 != 0, "Cannot create a CalendarItemStyle with a styleResId of 0");
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(i2, p016k0.a.f2848n);
        Rect rect = new Rect(typedArrayObtainStyledAttributes.getDimensionPixelOffset(0, 0), typedArrayObtainStyledAttributes.getDimensionPixelOffset(2, 0), typedArrayObtainStyledAttributes.getDimensionPixelOffset(1, 0), typedArrayObtainStyledAttributes.getDimensionPixelOffset(3, 0));
        A.a.F(context, typedArrayObtainStyledAttributes, 4);
        A.a.F(context, typedArrayObtainStyledAttributes, 9);
        A.a.F(context, typedArrayObtainStyledAttributes, 7);
        typedArrayObtainStyledAttributes.getDimensionPixelSize(8, 0);
        k.a(context, typedArrayObtainStyledAttributes.getResourceId(5, 0), typedArrayObtainStyledAttributes.getResourceId(6, 0), new a(0)).a();
        typedArrayObtainStyledAttributes.recycle();
        e eVar = new e(21);
        A.a.j(rect.left);
        A.a.j(rect.top);
        A.a.j(rect.right);
        A.a.j(rect.bottom);
        return eVar;
    }

    public static Path c(float f, float f2, float f3, float f4) {
        Path path = new Path();
        path.moveTo(f, f2);
        path.lineTo(f3, f4);
        return path;
    }

    public static boolean e(R.b bVar, Editable editable, int i2, int i3, boolean z2) {
        int iMin;
        if (editable == null || i2 < 0 || i3 < 0) {
            return false;
        }
        int selectionStart = Selection.getSelectionStart(editable);
        int selectionEnd = Selection.getSelectionEnd(editable);
        if (selectionStart == -1 || selectionEnd == -1 || selectionStart != selectionEnd) {
            return false;
        }
        if (z2) {
            int iMax = Math.max(i2, 0);
            int length = editable.length();
            if (selectionStart >= 0 && length >= selectionStart && iMax >= 0) {
                loop0: while (true) {
                    boolean z3 = false;
                    while (true) {
                        if (iMax == 0) {
                            break loop0;
                        }
                        selectionStart--;
                        if (selectionStart < 0) {
                            if (!z3) {
                                selectionStart = 0;
                                break loop0;
                            }
                            break loop0;
                        }
                        char cCharAt = editable.charAt(selectionStart);
                        if (z3) {
                            if (Character.isHighSurrogate(cCharAt)) {
                                iMax--;
                            }
                        } else if (!Character.isSurrogate(cCharAt)) {
                            iMax--;
                        } else if (!Character.isHighSurrogate(cCharAt)) {
                            z3 = true;
                        }
                        selectionStart = -1;
                        break loop0;
                    }
                }
            }
            selectionStart = -1;
            break loop0;
            int iMax2 = Math.max(i3, 0);
            iMin = editable.length();
            if (selectionEnd >= 0 && iMin >= selectionEnd && iMax2 >= 0) {
                loop2: while (true) {
                    boolean z4 = false;
                    while (true) {
                        if (iMax2 != 0) {
                            if (selectionEnd >= iMin) {
                                if (!z4) {
                                    break loop2;
                                }
                                break loop2;
                            }
                            char cCharAt2 = editable.charAt(selectionEnd);
                            if (z4) {
                                if (Character.isLowSurrogate(cCharAt2)) {
                                    iMax2--;
                                    selectionEnd++;
                                }
                            } else if (!Character.isSurrogate(cCharAt2)) {
                                iMax2--;
                                selectionEnd++;
                            } else if (!Character.isLowSurrogate(cCharAt2)) {
                                selectionEnd++;
                                z4 = true;
                            }
                            iMin = -1;
                            break loop2;
                        }
                        iMin = selectionEnd;
                        break loop2;
                    }
                }
            }
            iMin = -1;
            break loop2;
            if (selectionStart == -1 || iMin == -1) {
                return false;
            }
        } else {
            selectionStart = Math.max(selectionStart - i2, 0);
            iMin = Math.min(selectionEnd + i3, editable.length());
        }
        androidx.emoji2.text.v[] vVarArr = (androidx.emoji2.text.v[]) editable.getSpans(selectionStart, iMin, androidx.emoji2.text.v.class);
        if (vVarArr == null || vVarArr.length <= 0) {
            return false;
        }
        for (androidx.emoji2.text.v vVar : vVarArr) {
            int spanStart = editable.getSpanStart(vVar);
            int spanEnd = editable.getSpanEnd(vVar);
            selectionStart = Math.min(spanStart, selectionStart);
            iMin = Math.max(spanEnd, iMin);
        }
        int iMax3 = Math.max(selectionStart, 0);
        int iMin2 = Math.min(iMin, editable.length());
        bVar.beginBatchEdit();
        editable.delete(iMax3, iMin2);
        bVar.endBatchEdit();
        return true;
    }

    private final void g() {
    }

    private final void h(int i2, Serializable serializable) {
    }

    @Override // p011i.x
    public void a(p011i.m mVar, boolean z2) {
    }

    public Signature[] d(PackageManager packageManager, String str) {
        return packageManager.getPackageInfo(str, 64).signatures;
    }

    public boolean f(CharSequence charSequence) {
        return false;
    }

    public void i(B.i iVar, float f) {
        p021n.b bVar = (p021n.b) ((Drawable) iVar.b);
        p021n.a aVar = (p021n.a) iVar.f24c;
        boolean useCompatPadding = aVar.getUseCompatPadding();
        boolean preventCornerOverlap = aVar.getPreventCornerOverlap();
        if (f != bVar.f2891e || bVar.f != useCompatPadding || bVar.g != preventCornerOverlap) {
            bVar.f2891e = f;
            bVar.f = useCompatPadding;
            bVar.g = preventCornerOverlap;
            bVar.b(null);
            bVar.invalidateSelf();
        }
        if (!aVar.getUseCompatPadding()) {
            iVar.L(0, 0, 0, 0);
            return;
        }
        p021n.b bVar2 = (p021n.b) ((Drawable) iVar.b);
        float f2 = bVar2.f2891e;
        float f3 = bVar2.f2888a;
        int iCeil = (int) Math.ceil(p021n.c.a(f2, f3, aVar.getPreventCornerOverlap()));
        int iCeil2 = (int) Math.ceil(p021n.c.b(f2, f3, aVar.getPreventCornerOverlap()));
        iVar.L(iCeil, iCeil2, iCeil, iCeil2);
    }

    @Override // p011i.x
    public boolean l(p011i.m mVar) {
        return false;
    }

    @Override // X.f
    public void n(int i2, Serializable serializable) {
        String str;
        switch (this.f90a) {
            case 10:
                break;
            default:
                switch (i2) {
                    case 1:
                        str = "RESULT_INSTALL_SUCCESS";
                        break;
                    case 2:
                        str = "RESULT_ALREADY_INSTALLED";
                        break;
                    case 3:
                        str = "RESULT_UNSUPPORTED_ART_VERSION";
                        break;
                    case 4:
                        str = "RESULT_NOT_WRITABLE";
                        break;
                    case 5:
                        str = "RESULT_DESIRED_FORMAT_UNSUPPORTED";
                        break;
                    case 6:
                        str = "RESULT_BASELINE_PROFILE_NOT_FOUND";
                        break;
                    case 7:
                        str = "RESULT_IO_EXCEPTION";
                        break;
                    case 8:
                        str = "RESULT_PARSE_EXCEPTION";
                        break;
                    case 9:
                    default:
                        str = "";
                        break;
                    case 10:
                        str = "RESULT_INSTALL_SKIP_FILE_SUCCESS";
                        break;
                    case 11:
                        str = "RESULT_DELETE_SKIP_FILE_SUCCESS";
                        break;
                }
                if (i2 == 6 || i2 == 7 || i2 == 8) {
                    Log.e("ProfileInstaller", str, (Throwable) serializable);
                } else {
                    Log.d("ProfileInstaller", str);
                }
                break;
        }
    }

    @Override // X.f
    public void u() {
        switch (this.f90a) {
            case 10:
                break;
            default:
                Log.d("ProfileInstaller", "DIAGNOSTIC_PROFILE_IS_COMPRESSED");
                break;
        }
    }

    public /* synthetic */ e(int i2) {
        this.f90a = i2;
    }

    public /* synthetic */ e(View view, int i2) {
        this.f90a = i2;
    }

    public e(View view) {
        this.f90a = 3;
        if (Build.VERSION.SDK_INT >= 30) {
            new K.r(view, 2);
        } else {
            new e(view, 2);
        }
    }
}
