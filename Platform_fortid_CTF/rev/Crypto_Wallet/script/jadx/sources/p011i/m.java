package p011i;

import D.a;
import android.content.ActivityNotFoundException;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.content.res.Resources;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.os.Bundle;
import android.os.Parcelable;
import android.util.Log;
import android.util.SparseArray;
import android.view.KeyCharacterMap;
import android.view.KeyEvent;
import android.view.Menu;
import android.view.MenuItem;
import android.view.SubMenu;
import android.view.View;
import android.view.ViewConfiguration;
import java.lang.ref.WeakReference;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;

/* JADX INFO: loaded from: classes.dex */
public class m implements Menu {

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public static final int[] f2508y = {1, 4, 5, 3, 2, 0};

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Context f2509a;
    public final Resources b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f2510c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final boolean f2511d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public k f2512e;
    public final ArrayList f;
    public final ArrayList g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f2513h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final ArrayList f2514i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final ArrayList f2515j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f2516k;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public CharSequence f2518m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public Drawable f2519n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public View f2520o;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public o f2527v;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public boolean f2529x;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f2517l = 0;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public boolean f2521p = false;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f2522q = false;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public boolean f2523r = false;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public boolean f2524s = false;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final ArrayList f2525t = new ArrayList();

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final CopyOnWriteArrayList f2526u = new CopyOnWriteArrayList();

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public boolean f2528w = false;

    public m(Context context) {
        boolean zI;
        boolean z2 = false;
        this.f2509a = context;
        Resources resources = context.getResources();
        this.b = resources;
        this.f = new ArrayList();
        this.g = new ArrayList();
        this.f2513h = true;
        this.f2514i = new ArrayList();
        this.f2515j = new ArrayList();
        this.f2516k = true;
        if (resources.getConfiguration().keyboard != 1) {
            ViewConfiguration viewConfiguration = ViewConfiguration.get(context);
            if (Build.VERSION.SDK_INT >= 28) {
                zI = a.i(viewConfiguration);
            } else {
                Resources resources2 = context.getResources();
                int identifier = resources2.getIdentifier("config_showMenuShortcutsWhenKeyboardPresent", "bool", "android");
                zI = identifier != 0 && resources2.getBoolean(identifier);
            }
            if (zI) {
                z2 = true;
            }
        }
        this.f2511d = z2;
    }

    public final o a(int i2, int i3, int i4, CharSequence charSequence) {
        int i5;
        int i6 = ((-65536) & i4) >> 16;
        if (i6 < 0 || i6 >= 6) {
            throw new IllegalArgumentException("order does not contain a valid category.");
        }
        int i7 = (f2508y[i6] << 16) | (65535 & i4);
        o oVar = new o(this, i2, i3, i4, i7, charSequence, this.f2517l);
        ArrayList arrayList = this.f;
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            if (((o) arrayList.get(size)).f2537d <= i7) {
                i5 = size + 1;
                arrayList.add(i5, oVar);
                p(true);
                return oVar;
            }
        }
        i5 = 0;
        arrayList.add(i5, oVar);
        p(true);
        return oVar;
    }

    @Override // android.view.Menu
    public final MenuItem add(CharSequence charSequence) {
        return a(0, 0, 0, charSequence);
    }

    @Override // android.view.Menu
    public final int addIntentOptions(int i2, int i3, int i4, ComponentName componentName, Intent[] intentArr, Intent intent, int i5, MenuItem[] menuItemArr) {
        int i6;
        PackageManager packageManager = this.f2509a.getPackageManager();
        List<ResolveInfo> listQueryIntentActivityOptions = packageManager.queryIntentActivityOptions(componentName, intentArr, intent, 0);
        int size = listQueryIntentActivityOptions != null ? listQueryIntentActivityOptions.size() : 0;
        if ((i5 & 1) == 0) {
            removeGroup(i2);
        }
        for (int i7 = 0; i7 < size; i7++) {
            ResolveInfo resolveInfo = listQueryIntentActivityOptions.get(i7);
            int i8 = resolveInfo.specificIndex;
            Intent intent2 = new Intent(i8 < 0 ? intent : intentArr[i8]);
            ActivityInfo activityInfo = resolveInfo.activityInfo;
            intent2.setComponent(new ComponentName(activityInfo.applicationInfo.packageName, activityInfo.name));
            o oVarA = a(i2, i3, i4, resolveInfo.loadLabel(packageManager));
            oVarA.setIcon(resolveInfo.loadIcon(packageManager));
            oVarA.g = intent2;
            if (menuItemArr != null && (i6 = resolveInfo.specificIndex) >= 0) {
                menuItemArr[i6] = oVarA;
            }
        }
        return size;
    }

    @Override // android.view.Menu
    public final SubMenu addSubMenu(CharSequence charSequence) {
        return addSubMenu(0, 0, 0, charSequence);
    }

    public final void b(y yVar, Context context) {
        this.f2526u.add(new WeakReference(yVar));
        yVar.g(context, this);
        this.f2516k = true;
    }

    public final void c(boolean z2) {
        if (this.f2524s) {
            return;
        }
        this.f2524s = true;
        CopyOnWriteArrayList<WeakReference> copyOnWriteArrayList = this.f2526u;
        for (WeakReference weakReference : copyOnWriteArrayList) {
            y yVar = (y) weakReference.get();
            if (yVar == null) {
                copyOnWriteArrayList.remove(weakReference);
            } else {
                yVar.a(this, z2);
            }
        }
        this.f2524s = false;
    }

    @Override // android.view.Menu
    public final void clear() {
        o oVar = this.f2527v;
        if (oVar != null) {
            d(oVar);
        }
        this.f.clear();
        p(true);
    }

    public final void clearHeader() {
        this.f2519n = null;
        this.f2518m = null;
        this.f2520o = null;
        p(false);
    }

    @Override // android.view.Menu
    public final void close() {
        c(true);
    }

    public boolean d(o oVar) {
        CopyOnWriteArrayList<WeakReference> copyOnWriteArrayList = this.f2526u;
        boolean zD = false;
        if (!copyOnWriteArrayList.isEmpty() && this.f2527v == oVar) {
            w();
            for (WeakReference weakReference : copyOnWriteArrayList) {
                y yVar = (y) weakReference.get();
                if (yVar != null) {
                    zD = yVar.d(oVar);
                    if (zD) {
                        break;
                    }
                } else {
                    copyOnWriteArrayList.remove(weakReference);
                }
            }
            v();
            if (zD) {
                this.f2527v = null;
            }
        }
        return zD;
    }

    public boolean e(m mVar, MenuItem menuItem) {
        k kVar = this.f2512e;
        return kVar != null && kVar.o(mVar, menuItem);
    }

    public boolean f(o oVar) {
        CopyOnWriteArrayList<WeakReference> copyOnWriteArrayList = this.f2526u;
        boolean zJ = false;
        if (copyOnWriteArrayList.isEmpty()) {
            return false;
        }
        w();
        for (WeakReference weakReference : copyOnWriteArrayList) {
            y yVar = (y) weakReference.get();
            if (yVar != null) {
                zJ = yVar.j(oVar);
                if (zJ) {
                    break;
                }
            } else {
                copyOnWriteArrayList.remove(weakReference);
            }
        }
        v();
        if (zJ) {
            this.f2527v = oVar;
        }
        return zJ;
    }

    @Override // android.view.Menu
    public final MenuItem findItem(int i2) {
        MenuItem menuItemFindItem;
        ArrayList arrayList = this.f;
        int size = arrayList.size();
        for (int i3 = 0; i3 < size; i3++) {
            o oVar = (o) arrayList.get(i3);
            if (oVar.f2535a == i2) {
                return oVar;
            }
            if (oVar.hasSubMenu() && (menuItemFindItem = oVar.f2546o.findItem(i2)) != null) {
                return menuItemFindItem;
            }
        }
        return null;
    }

    public final o g(int i2, KeyEvent keyEvent) {
        ArrayList arrayList = this.f2525t;
        arrayList.clear();
        h(arrayList, i2, keyEvent);
        if (arrayList.isEmpty()) {
            return null;
        }
        int metaState = keyEvent.getMetaState();
        KeyCharacterMap.KeyData keyData = new KeyCharacterMap.KeyData();
        keyEvent.getKeyData(keyData);
        int size = arrayList.size();
        if (size == 1) {
            return (o) arrayList.get(0);
        }
        boolean zN = n();
        for (int i3 = 0; i3 < size; i3++) {
            o oVar = (o) arrayList.get(i3);
            char c2 = zN ? oVar.f2541j : oVar.f2539h;
            char[] cArr = keyData.meta;
            if ((c2 == cArr[0] && (metaState & 2) == 0) || ((c2 == cArr[2] && (metaState & 2) != 0) || (zN && c2 == '\b' && i2 == 67))) {
                return oVar;
            }
        }
        return null;
    }

    @Override // android.view.Menu
    public final MenuItem getItem(int i2) {
        return (MenuItem) this.f.get(i2);
    }

    /* JADX WARN: Code duplicated, block: B:30:0x0069  */
    public final void h(ArrayList arrayList, int i2, KeyEvent keyEvent) {
        boolean zN = n();
        int modifiers = keyEvent.getModifiers();
        KeyCharacterMap.KeyData keyData = new KeyCharacterMap.KeyData();
        if (keyEvent.getKeyData(keyData) || i2 == 67) {
            ArrayList arrayList2 = this.f;
            int size = arrayList2.size();
            for (int i3 = 0; i3 < size; i3++) {
                o oVar = (o) arrayList2.get(i3);
                if (oVar.hasSubMenu()) {
                    oVar.f2546o.h(arrayList, i2, keyEvent);
                }
                char c2 = zN ? oVar.f2541j : oVar.f2539h;
                if ((modifiers & 69647) == ((zN ? oVar.f2542k : oVar.f2540i) & 69647) && c2 != 0) {
                    char[] cArr = keyData.meta;
                    if (c2 != cArr[0] && c2 != cArr[2]) {
                        if (zN && c2 == '\b') {
                            if (i2 == 67) {
                            }
                        }
                    }
                    if (oVar.isEnabled()) {
                        arrayList.add(oVar);
                    }
                }
            }
        }
    }

    @Override // android.view.Menu
    public final boolean hasVisibleItems() {
        if (this.f2529x) {
            return true;
        }
        ArrayList arrayList = this.f;
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            if (((o) arrayList.get(i2)).isVisible()) {
                return true;
            }
        }
        return false;
    }

    public final void i() {
        ArrayList arrayListL = l();
        if (this.f2516k) {
            CopyOnWriteArrayList<WeakReference> copyOnWriteArrayList = this.f2526u;
            boolean zF = false;
            for (WeakReference weakReference : copyOnWriteArrayList) {
                y yVar = (y) weakReference.get();
                if (yVar == null) {
                    copyOnWriteArrayList.remove(weakReference);
                } else {
                    zF |= yVar.f();
                }
            }
            ArrayList arrayList = this.f2514i;
            ArrayList arrayList2 = this.f2515j;
            if (zF) {
                arrayList.clear();
                arrayList2.clear();
                int size = arrayListL.size();
                for (int i2 = 0; i2 < size; i2++) {
                    o oVar = (o) arrayListL.get(i2);
                    if (oVar.f()) {
                        arrayList.add(oVar);
                    } else {
                        arrayList2.add(oVar);
                    }
                }
            } else {
                arrayList.clear();
                arrayList2.clear();
                arrayList2.addAll(l());
            }
            this.f2516k = false;
        }
    }

    @Override // android.view.Menu
    public final boolean isShortcutKey(int i2, KeyEvent keyEvent) {
        return g(i2, keyEvent) != null;
    }

    public String j() {
        return "android:menu:actionviewstates";
    }

    public m k() {
        return this;
    }

    public final ArrayList l() {
        boolean z2 = this.f2513h;
        ArrayList arrayList = this.g;
        if (!z2) {
            return arrayList;
        }
        arrayList.clear();
        ArrayList arrayList2 = this.f;
        int size = arrayList2.size();
        for (int i2 = 0; i2 < size; i2++) {
            o oVar = (o) arrayList2.get(i2);
            if (oVar.isVisible()) {
                arrayList.add(oVar);
            }
        }
        this.f2513h = false;
        this.f2516k = true;
        return arrayList;
    }

    public boolean m() {
        return this.f2528w;
    }

    public boolean n() {
        return this.f2510c;
    }

    public boolean o() {
        return this.f2511d;
    }

    public final void p(boolean z2) {
        if (this.f2521p) {
            this.f2522q = true;
            if (z2) {
                this.f2523r = true;
                return;
            }
            return;
        }
        if (z2) {
            this.f2513h = true;
            this.f2516k = true;
        }
        CopyOnWriteArrayList<WeakReference> copyOnWriteArrayList = this.f2526u;
        if (copyOnWriteArrayList.isEmpty()) {
            return;
        }
        w();
        for (WeakReference weakReference : copyOnWriteArrayList) {
            y yVar = (y) weakReference.get();
            if (yVar == null) {
                copyOnWriteArrayList.remove(weakReference);
            } else {
                yVar.c();
            }
        }
        v();
    }

    @Override // android.view.Menu
    public final boolean performIdentifierAction(int i2, int i3) {
        return q(findItem(i2), null, i3);
    }

    @Override // android.view.Menu
    public final boolean performShortcut(int i2, KeyEvent keyEvent, int i3) {
        o oVarG = g(i2, keyEvent);
        boolean zQ = oVarG != null ? q(oVarG, null, i3) : false;
        if ((i3 & 2) != 0) {
            c(true);
        }
        return zQ;
    }

    /* JADX WARN: Code duplicated, block: B:11:0x0018  */
    /* JADX WARN: Code duplicated, block: B:32:0x0051  */
    /* JADX WARN: Code duplicated, block: B:35:0x0058  */
    /* JADX WARN: Code duplicated, block: B:37:0x005f  */
    /* JADX WARN: Code duplicated, block: B:38:0x0064  */
    /* JADX WARN: Code duplicated, block: B:45:0x0075  */
    /* JADX WARN: Code duplicated, block: B:47:0x0079  */
    /* JADX WARN: Code duplicated, block: B:50:0x0082  */
    /* JADX WARN: Code duplicated, block: B:53:0x0094  */
    /* JADX WARN: Code duplicated, block: B:57:0x00a7 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:58:0x00a9  */
    /* JADX WARN: Code duplicated, block: B:62:0x00b7  */
    /* JADX WARN: Code duplicated, block: B:69:0x00d3  */
    /* JADX WARN: Code duplicated, block: B:75:0x00c9 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:76:0x00cb A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:77:0x00c5 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:79:0x00b1 A[SYNTHETIC] */
    public final boolean q(MenuItem menuItem, y yVar, int i2) {
        p pVar;
        boolean zExpandActionView;
        p pVar2;
        boolean z2;
        E e2;
        CopyOnWriteArrayList<WeakReference> copyOnWriteArrayList;
        y yVar2;
        o oVar = (o) menuItem;
        boolean zK = false;
        if (oVar == null || !oVar.isEnabled()) {
            return false;
        }
        MenuItem.OnMenuItemClickListener onMenuItemClickListener = oVar.f2547p;
        if (onMenuItemClickListener == null || !onMenuItemClickListener.onMenuItemClick(oVar)) {
            m mVar = oVar.f2545n;
            if (mVar.e(mVar, oVar)) {
                zExpandActionView = true;
            } else {
                Intent intent = oVar.g;
                if (intent != null) {
                    try {
                        mVar.f2509a.startActivity(intent);
                    } catch (ActivityNotFoundException e3) {
                        Log.e("MenuItemImpl", "Can't find activity to handle intent; ignoring", e3);
                        pVar = oVar.f2532A;
                        if (pVar == null) {
                        }
                        zExpandActionView = false;
                        pVar2 = oVar.f2532A;
                        if (pVar2 == null) {
                            z2 = false;
                        } else {
                            z2 = false;
                        }
                        if (oVar.e()) {
                            zExpandActionView |= oVar.expandActionView();
                            if (zExpandActionView) {
                                c(true);
                            }
                        } else if (oVar.hasSubMenu()) {
                            if ((i2 & 4) == 0) {
                                c(false);
                            }
                            if (!oVar.hasSubMenu()) {
                                E e4 = new E(this.f2509a, this, oVar);
                                oVar.f2546o = e4;
                                e4.setHeaderTitle(oVar.f2538e);
                            }
                            e2 = oVar.f2546o;
                            if (z2) {
                                pVar2.f2559c.getClass();
                                pVar2.b.onPrepareSubMenu(e2);
                            }
                            copyOnWriteArrayList = this.f2526u;
                            if (!copyOnWriteArrayList.isEmpty()) {
                                if (yVar != null) {
                                }
                                for (WeakReference weakReference : copyOnWriteArrayList) {
                                    yVar2 = (y) weakReference.get();
                                    if (yVar2 == null) {
                                        copyOnWriteArrayList.remove(weakReference);
                                    } else if (!zK) {
                                        zK = yVar2.k(e2);
                                    }
                                }
                            }
                            zExpandActionView |= zK;
                            if (!zExpandActionView) {
                                c(true);
                            }
                        } else {
                            if ((i2 & 4) == 0) {
                                c(false);
                            }
                            if (!oVar.hasSubMenu()) {
                                E e5 = new E(this.f2509a, this, oVar);
                                oVar.f2546o = e5;
                                e5.setHeaderTitle(oVar.f2538e);
                            }
                            e2 = oVar.f2546o;
                            if (z2) {
                                pVar2.f2559c.getClass();
                                pVar2.b.onPrepareSubMenu(e2);
                            }
                            copyOnWriteArrayList = this.f2526u;
                            if (!copyOnWriteArrayList.isEmpty()) {
                                zK = yVar != null ? yVar.k(e2) : false;
                                while (r8.hasNext()) {
                                    yVar2 = (y) weakReference.get();
                                    if (yVar2 == null) {
                                        copyOnWriteArrayList.remove(weakReference);
                                    } else if (!zK) {
                                        zK = yVar2.k(e2);
                                    }
                                }
                            }
                            zExpandActionView |= zK;
                            if (!zExpandActionView) {
                                c(true);
                            }
                        }
                        return zExpandActionView;
                    }
                    zExpandActionView = true;
                } else {
                    pVar = oVar.f2532A;
                    if (pVar == null && pVar.b.onPerformDefaultAction()) {
                        zExpandActionView = true;
                    } else {
                        zExpandActionView = false;
                    }
                }
            }
        } else {
            zExpandActionView = true;
        }
        pVar2 = oVar.f2532A;
        if (pVar2 == null && pVar2.b.hasSubMenu()) {
            z2 = true;
        } else {
            z2 = false;
        }
        if (oVar.e()) {
            zExpandActionView |= oVar.expandActionView();
            if (zExpandActionView) {
                c(true);
            }
        } else if (oVar.hasSubMenu() || z2) {
            if ((i2 & 4) == 0) {
                c(false);
            }
            if (!oVar.hasSubMenu()) {
                E e6 = new E(this.f2509a, this, oVar);
                oVar.f2546o = e6;
                e6.setHeaderTitle(oVar.f2538e);
            }
            e2 = oVar.f2546o;
            if (z2) {
                pVar2.f2559c.getClass();
                pVar2.b.onPrepareSubMenu(e2);
            }
            copyOnWriteArrayList = this.f2526u;
            if (!copyOnWriteArrayList.isEmpty()) {
                if (yVar != null) {
                }
                while (r8.hasNext()) {
                    yVar2 = (y) weakReference.get();
                    if (yVar2 == null) {
                        copyOnWriteArrayList.remove(weakReference);
                    } else if (!zK) {
                        zK = yVar2.k(e2);
                    }
                }
            }
            zExpandActionView |= zK;
            if (!zExpandActionView) {
                c(true);
            }
        } else if ((i2 & 1) == 0) {
            c(true);
        }
        return zExpandActionView;
    }

    public final void r(y yVar) {
        CopyOnWriteArrayList<WeakReference> copyOnWriteArrayList = this.f2526u;
        for (WeakReference weakReference : copyOnWriteArrayList) {
            y yVar2 = (y) weakReference.get();
            if (yVar2 == null || yVar2 == yVar) {
                copyOnWriteArrayList.remove(weakReference);
            }
        }
    }

    @Override // android.view.Menu
    public final void removeGroup(int i2) {
        ArrayList arrayList = this.f;
        int size = arrayList.size();
        int i3 = 0;
        int i4 = 0;
        while (true) {
            if (i4 >= size) {
                i4 = -1;
                break;
            } else if (((o) arrayList.get(i4)).b == i2) {
                break;
            } else {
                i4++;
            }
        }
        if (i4 >= 0) {
            int size2 = arrayList.size() - i4;
            while (true) {
                int i5 = i3 + 1;
                if (i3 >= size2 || ((o) arrayList.get(i4)).b != i2) {
                    break;
                }
                if (i4 >= 0) {
                    ArrayList arrayList2 = this.f;
                    if (i4 < arrayList2.size()) {
                        arrayList2.remove(i4);
                    }
                }
                i3 = i5;
            }
            p(true);
        }
    }

    @Override // android.view.Menu
    public final void removeItem(int i2) {
        ArrayList arrayList = this.f;
        int size = arrayList.size();
        int i3 = 0;
        while (true) {
            if (i3 >= size) {
                i3 = -1;
                break;
            } else if (((o) arrayList.get(i3)).f2535a == i2) {
                break;
            } else {
                i3++;
            }
        }
        if (i3 >= 0) {
            ArrayList arrayList2 = this.f;
            if (i3 >= arrayList2.size()) {
                return;
            }
            arrayList2.remove(i3);
            p(true);
        }
    }

    public final void s(Bundle bundle) {
        MenuItem menuItemFindItem;
        if (bundle == null) {
            return;
        }
        SparseArray<Parcelable> sparseParcelableArray = bundle.getSparseParcelableArray(j());
        int size = this.f.size();
        for (int i2 = 0; i2 < size; i2++) {
            MenuItem item = getItem(i2);
            View actionView = item.getActionView();
            if (actionView != null && actionView.getId() != -1) {
                actionView.restoreHierarchyState(sparseParcelableArray);
            }
            if (item.hasSubMenu()) {
                ((E) item.getSubMenu()).s(bundle);
            }
        }
        int i3 = bundle.getInt("android:menu:expandedactionview");
        if (i3 <= 0 || (menuItemFindItem = findItem(i3)) == null) {
            return;
        }
        menuItemFindItem.expandActionView();
    }

    @Override // android.view.Menu
    public final void setGroupCheckable(int i2, boolean z2, boolean z3) {
        ArrayList arrayList = this.f;
        int size = arrayList.size();
        for (int i3 = 0; i3 < size; i3++) {
            o oVar = (o) arrayList.get(i3);
            if (oVar.b == i2) {
                oVar.f2555x = (oVar.f2555x & (-5)) | (z3 ? 4 : 0);
                oVar.setCheckable(z2);
            }
        }
    }

    @Override // android.view.Menu
    public void setGroupDividerEnabled(boolean z2) {
        this.f2528w = z2;
    }

    @Override // android.view.Menu
    public final void setGroupEnabled(int i2, boolean z2) {
        ArrayList arrayList = this.f;
        int size = arrayList.size();
        for (int i3 = 0; i3 < size; i3++) {
            o oVar = (o) arrayList.get(i3);
            if (oVar.b == i2) {
                oVar.setEnabled(z2);
            }
        }
    }

    @Override // android.view.Menu
    public final void setGroupVisible(int i2, boolean z2) {
        ArrayList arrayList = this.f;
        int size = arrayList.size();
        boolean z3 = false;
        for (int i3 = 0; i3 < size; i3++) {
            o oVar = (o) arrayList.get(i3);
            if (oVar.b == i2) {
                int i4 = oVar.f2555x;
                int i5 = (i4 & (-9)) | (z2 ? 0 : 8);
                oVar.f2555x = i5;
                if (i4 != i5) {
                    z3 = true;
                }
            }
        }
        if (z3) {
            p(true);
        }
    }

    @Override // android.view.Menu
    public void setQwertyMode(boolean z2) {
        this.f2510c = z2;
        p(false);
    }

    @Override // android.view.Menu
    public final int size() {
        return this.f.size();
    }

    public final void t(Bundle bundle) {
        int size = this.f.size();
        SparseArray<? extends Parcelable> sparseArray = null;
        for (int i2 = 0; i2 < size; i2++) {
            MenuItem item = getItem(i2);
            View actionView = item.getActionView();
            if (actionView != null && actionView.getId() != -1) {
                if (sparseArray == null) {
                    sparseArray = new SparseArray<>();
                }
                actionView.saveHierarchyState(sparseArray);
                if (item.isActionViewExpanded()) {
                    bundle.putInt("android:menu:expandedactionview", item.getItemId());
                }
            }
            if (item.hasSubMenu()) {
                ((E) item.getSubMenu()).t(bundle);
            }
        }
        if (sparseArray != null) {
            bundle.putSparseParcelableArray(j(), sparseArray);
        }
    }

    public final void u(int i2, CharSequence charSequence, int i3, Drawable drawable, View view) {
        if (view != null) {
            this.f2520o = view;
            this.f2518m = null;
            this.f2519n = null;
        } else {
            if (i2 > 0) {
                this.f2518m = this.b.getText(i2);
            } else if (charSequence != null) {
                this.f2518m = charSequence;
            }
            if (i3 > 0) {
                this.f2519n = this.f2509a.getDrawable(i3);
            } else if (drawable != null) {
                this.f2519n = drawable;
            }
            this.f2520o = null;
        }
        p(false);
    }

    public final void v() {
        this.f2521p = false;
        if (this.f2522q) {
            this.f2522q = false;
            p(this.f2523r);
        }
    }

    public final void w() {
        if (this.f2521p) {
            return;
        }
        this.f2521p = true;
        this.f2522q = false;
        this.f2523r = false;
    }

    @Override // android.view.Menu
    public final MenuItem add(int i2) {
        return a(0, 0, 0, this.b.getString(i2));
    }

    @Override // android.view.Menu
    public final SubMenu addSubMenu(int i2) {
        return addSubMenu(0, 0, 0, this.b.getString(i2));
    }

    @Override // android.view.Menu
    public final MenuItem add(int i2, int i3, int i4, CharSequence charSequence) {
        return a(i2, i3, i4, charSequence);
    }

    @Override // android.view.Menu
    public final SubMenu addSubMenu(int i2, int i3, int i4, CharSequence charSequence) {
        o oVarA = a(i2, i3, i4, charSequence);
        E e2 = new E(this.f2509a, this, oVarA);
        oVarA.f2546o = e2;
        e2.setHeaderTitle(oVarA.f2538e);
        return e2;
    }

    @Override // android.view.Menu
    public final MenuItem add(int i2, int i3, int i4, int i5) {
        return a(i2, i3, i4, this.b.getString(i5));
    }

    @Override // android.view.Menu
    public final SubMenu addSubMenu(int i2, int i3, int i4, int i5) {
        return addSubMenu(i2, i3, i4, this.b.getString(i5));
    }
}
