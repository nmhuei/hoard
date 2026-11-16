package p009h;

import android.app.Activity;
import android.content.Context;
import android.content.ContextWrapper;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.content.res.XmlResourceParser;
import android.util.AttributeSet;
import android.util.Log;
import android.util.Xml;
import android.view.InflateException;
import android.view.Menu;
import android.view.MenuInflater;
import android.view.SubMenu;
import java.io.IOException;
import org.xmlpull.v1.XmlPullParserException;
import p004d.a;
import p011i.m;
import p011i.p;
import p013j.AbstractC0137m0;

/* JADX INFO: loaded from: classes.dex */
public final class h extends MenuInflater {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final Class[] f2418e;
    public static final Class[] f;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Object[] f2419a;
    public final Object[] b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Context f2420c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Object f2421d;

    static {
        Class[] clsArr = {Context.class};
        f2418e = clsArr;
        f = clsArr;
    }

    public h(Context context) {
        super(context);
        this.f2420c = context;
        Object[] objArr = {context};
        this.f2419a = objArr;
        this.b = objArr;
    }

    public static Object a(Object obj) {
        return (!(obj instanceof Activity) && (obj instanceof ContextWrapper)) ? a(((ContextWrapper) obj).getBaseContext()) : obj;
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r16v0, types: [h.h] */
    /* JADX WARN: Type inference failed for: r3v15, types: [android.content.res.TypedArray] */
    /* JADX WARN: Type inference failed for: r4v0 */
    /* JADX WARN: Type inference failed for: r4v1, types: [boolean, int] */
    /* JADX WARN: Type inference failed for: r4v60 */
    /* JADX WARN: Type inference failed for: r6v21 */
    /* JADX WARN: Type inference failed for: r6v23 */
    /* JADX WARN: Type inference failed for: r6v24 */
    /* JADX WARN: Type inference failed for: r6v25 */
    /* JADX WARN: Type inference failed for: r6v26 */
    /* JADX WARN: Type inference failed for: r6v28 */
    /* JADX WARN: Type inference failed for: r6v4 */
    /* JADX WARN: Type inference failed for: r6v5 */
    /* JADX WARN: Type inference failed for: r6v9 */
    public final void b(XmlResourceParser xmlResourceParser, AttributeSet attributeSet, Menu menu) throws XmlPullParserException, IOException {
        ?? r4;
        int i2;
        ?? r6;
        ColorStateList colorStateList;
        int resourceId;
        g gVar = new g(this, menu);
        int eventType = xmlResourceParser.getEventType();
        do {
            r4 = 1;
            i2 = 2;
            if (eventType == 2) {
                String name = xmlResourceParser.getName();
                if (!name.equals("menu")) {
                    throw new RuntimeException("Expecting menu, got ".concat(name));
                }
                eventType = xmlResourceParser.next();
                break;
            }
            eventType = xmlResourceParser.next();
        } while (eventType != 1);
        boolean z2 = false;
        boolean z3 = false;
        String str = null;
        while (!z2) {
            if (eventType == r4) {
                throw new RuntimeException("Unexpected end of document");
            }
            if (eventType == i2) {
                if (!z3) {
                    String name2 = xmlResourceParser.getName();
                    boolean zEquals = name2.equals("group");
                    h hVar = gVar.f2394E;
                    if (zEquals) {
                        ?? ObtainStyledAttributes = hVar.f2420c.obtainStyledAttributes(attributeSet, a.f1989p);
                        gVar.b = ObtainStyledAttributes.getResourceId(r4, 0);
                        gVar.f2396c = ObtainStyledAttributes.getInt(3, 0);
                        gVar.f2397d = ObtainStyledAttributes.getInt(4, 0);
                        gVar.f2398e = ObtainStyledAttributes.getInt(5, 0);
                        gVar.f = ObtainStyledAttributes.getBoolean(2, r4);
                        gVar.g = ObtainStyledAttributes.getBoolean(0, r4);
                        ObtainStyledAttributes.recycle();
                    } else if (name2.equals("item")) {
                        Context context = hVar.f2420c;
                        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, a.f1990q);
                        gVar.f2400i = typedArrayObtainStyledAttributes.getResourceId(2, 0);
                        gVar.f2401j = (typedArrayObtainStyledAttributes.getInt(5, gVar.f2396c) & (-65536)) | (typedArrayObtainStyledAttributes.getInt(6, gVar.f2397d) & 65535);
                        gVar.f2402k = typedArrayObtainStyledAttributes.getText(7);
                        gVar.f2403l = typedArrayObtainStyledAttributes.getText(8);
                        gVar.f2404m = typedArrayObtainStyledAttributes.getResourceId(0, 0);
                        String string = typedArrayObtainStyledAttributes.getString(9);
                        gVar.f2405n = string == null ? (char) 0 : string.charAt(0);
                        gVar.f2406o = typedArrayObtainStyledAttributes.getInt(16, 4096);
                        String string2 = typedArrayObtainStyledAttributes.getString(10);
                        gVar.f2407p = string2 == null ? (char) 0 : string2.charAt(0);
                        gVar.f2408q = typedArrayObtainStyledAttributes.getInt(20, 4096);
                        if (typedArrayObtainStyledAttributes.hasValue(11)) {
                            gVar.f2409r = typedArrayObtainStyledAttributes.getBoolean(11, false) ? 1 : 0;
                        } else {
                            gVar.f2409r = gVar.f2398e;
                        }
                        gVar.f2410s = typedArrayObtainStyledAttributes.getBoolean(3, false);
                        gVar.f2411t = typedArrayObtainStyledAttributes.getBoolean(4, gVar.f);
                        gVar.f2412u = typedArrayObtainStyledAttributes.getBoolean(1, gVar.g);
                        gVar.f2413v = typedArrayObtainStyledAttributes.getInt(21, -1);
                        gVar.f2416y = typedArrayObtainStyledAttributes.getString(12);
                        gVar.f2414w = typedArrayObtainStyledAttributes.getResourceId(13, 0);
                        gVar.f2415x = typedArrayObtainStyledAttributes.getString(15);
                        String string3 = typedArrayObtainStyledAttributes.getString(14);
                        boolean z4 = string3 != null;
                        if (z4 && gVar.f2414w == 0 && gVar.f2415x == null) {
                            gVar.f2417z = (p) gVar.a(string3, f, hVar.b);
                        } else {
                            if (z4) {
                                Log.w("SupportMenuInflater", "Ignoring attribute 'actionProviderClass'. Action view already specified.");
                            }
                            gVar.f2417z = null;
                        }
                        gVar.f2390A = typedArrayObtainStyledAttributes.getText(17);
                        gVar.f2391B = typedArrayObtainStyledAttributes.getText(22);
                        if (typedArrayObtainStyledAttributes.hasValue(19)) {
                            gVar.f2393D = AbstractC0137m0.b(typedArrayObtainStyledAttributes.getInt(19, -1), gVar.f2393D);
                        } else {
                            gVar.f2393D = null;
                        }
                        if (typedArrayObtainStyledAttributes.hasValue(18)) {
                            if (!typedArrayObtainStyledAttributes.hasValue(18) || (resourceId = typedArrayObtainStyledAttributes.getResourceId(18, 0)) == 0 || (colorStateList = A.a.D(context, resourceId)) == null) {
                                colorStateList = typedArrayObtainStyledAttributes.getColorStateList(18);
                            }
                            gVar.f2392C = colorStateList;
                        } else {
                            gVar.f2392C = null;
                        }
                        typedArrayObtainStyledAttributes.recycle();
                        gVar.f2399h = false;
                        r6 = 1;
                    } else if (name2.equals("menu")) {
                        r6 = 1;
                        gVar.f2399h = true;
                        SubMenu subMenuAddSubMenu = gVar.f2395a.addSubMenu(gVar.b, gVar.f2400i, gVar.f2401j, gVar.f2402k);
                        gVar.b(subMenuAddSubMenu.getItem());
                        b(xmlResourceParser, attributeSet, subMenuAddSubMenu);
                    } else {
                        r6 = 1;
                        str = name2;
                        z3 = true;
                    }
                }
                r6 = r4;
                z2 = z2;
            } else if (eventType != 3) {
                r6 = r4;
                z2 = z2;
            } else {
                String name3 = xmlResourceParser.getName();
                if (z3 && name3.equals(str)) {
                    r6 = r4;
                    z3 = false;
                    str = null;
                } else {
                    if (name3.equals("group")) {
                        gVar.b = 0;
                        gVar.f2396c = 0;
                        gVar.f2397d = 0;
                        gVar.f2398e = 0;
                        gVar.f = r4;
                        gVar.g = r4;
                    } else if (name3.equals("item")) {
                        if (!gVar.f2399h) {
                            p pVar = gVar.f2417z;
                            if (pVar == null || !pVar.b.hasSubMenu()) {
                                gVar.f2399h = r4;
                                gVar.b(gVar.f2395a.add(gVar.b, gVar.f2400i, gVar.f2401j, gVar.f2402k));
                            } else {
                                gVar.f2399h = r4;
                                gVar.b(gVar.f2395a.addSubMenu(gVar.b, gVar.f2400i, gVar.f2401j, gVar.f2402k).getItem());
                            }
                        }
                    } else if (name3.equals("menu")) {
                        ?? r7 = r4;
                        z2 = r7 == true ? 1 : 0;
                        r6 = r7;
                    }
                    r6 = r4;
                    z2 = z2;
                }
            }
            eventType = xmlResourceParser.next();
            r4 = r6;
            i2 = 2;
            z2 = z2;
            z3 = z3;
        }
    }

    @Override // android.view.MenuInflater
    public final void inflate(int i2, Menu menu) {
        if (!(menu instanceof m)) {
            super.inflate(i2, menu);
            return;
        }
        XmlResourceParser layout = null;
        boolean z2 = false;
        try {
            try {
                layout = this.f2420c.getResources().getLayout(i2);
                AttributeSet attributeSetAsAttributeSet = Xml.asAttributeSet(layout);
                if (menu instanceof m) {
                    m mVar = (m) menu;
                    if (!mVar.f2521p) {
                        mVar.w();
                        z2 = true;
                    }
                }
                b(layout, attributeSetAsAttributeSet, menu);
                if (z2) {
                    ((m) menu).v();
                }
                layout.close();
            } catch (IOException e2) {
                throw new InflateException("Error inflating menu XML", e2);
            } catch (XmlPullParserException e3) {
                throw new InflateException("Error inflating menu XML", e3);
            }
        } catch (Throwable th) {
            if (z2) {
                ((m) menu).v();
            }
            if (layout != null) {
                layout.close();
            }
            throw th;
        }
    }
}
