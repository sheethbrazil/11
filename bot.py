# bot.py  (BOT 1: Panel + Welcome + Applications)
# discord.py 2.x
# pip install -U discord.py

import os
import discord
from discord.ext import commands

# =========================
# CONFIG
# =========================
TOKEN = os.getenv("TOKEN", "")  # Railway Variables: TOKEN

# Panel (رسالة ثابتة)
PANEL_CHANNEL_ID = 1471983685703176376

# Welcome (ترحيب عند دخول عضو)
WELCOME_CHANNEL_ID = 1429240464720134288

# رومات داخل الترحيب
CHAT_CHANNEL_ID = 1471529008100282519
RULES_CHANNEL_ID = 1429240462014943243
SUPPORT_CHANNEL_ID = 1468769718029779146

# Applications
APPLICATIONS_CHANNEL_ID = 1471981262351634474

# Roles (قبول)
STAFF_ROLE_ID = 1471958610526343188
KICK_ROLE_ID  = 1429240279948595292

# Embed color
EMBED_COLOR = 0xF1C95E  # #f1c95e

# صورة تركي (حط الرابط)
TURKI_IMAGE_URL = ""  # مثال: "https://cdn.discordapp.com/attachments/1471962853538791588/1472938049565491322/48f4339553e1240f6264d2f0e611d49b.webp?ex=699463f4&is=69931274&hm=db078b771410ef3dffb34e3b167dbd6af226e4920113213761d38728e9deb361&"

# صورة بانر البانل (اختياري)
PANEL_BANNER_URL = ""  # مثال: "https://cdn.discordapp.com/....webp"

# السوشال
LINK_TIKTOK = "https://www.tiktok.com/@turkixg0?is_from_webapp=1&sender_device=pc"
LINK_WHATSAPP = "https://whatsapp.com/channel/0029VbBbXRz5fM5bQJk4fR2i"
LINK_INSTAGRAM = "https://www.instagram.com/turkixg1_b7?igsh=Y3ZlazN4a3B4eG40"
LINK_TWITTER = "https://x.com/turki_m18"
LINK_KICK = "https://kick.com/turkixg1-b7"

# ايموجيات السوشال (نفس اللي عطيتني)
EMOJI_TIKTOK = "<:tiktok:1471977399083077672>"
EMOJI_INSTA  = "<:instagram:1471977324059689062>"
EMOJI_TWIT   = "<:twitter:1471977160884355145>"
EMOJI_WA     = "<:whatsapp:1471977202642845726>"
EMOJI_KICK   = "<:kick:1471977584433823934>"

# ايموجي الترحيب بدل القلب
WELCOME_EMOJI = str(discord.PartialEmoji(name="e", id=1458212400678440992))

# =========================
# TEXTS
# =========================
PANEL_TITLE = "TurkixG1 Community"
PANEL_TEXT = (
    "مرحبًا بك 👋\n\n"
    "اختر من الأزرار بالأسفل لعرض القوانين، معلومات السيرفر، السوشال ميديا، أو التقديم.\n\n"
    "⚠️ ممنوع منشن تركي أو أي ستريمر/صانع محتوى."
)

SERVER_RULES_TEXT = (
    "**📜 قوانين السيرفر**\n\n"
    "احترام جميع الأعضاء والآراء.\n"
    "يمنع النشر بأي شكل (سيرفرات/قنوات/حسابات...).\n"
    "يمنع السب والتحريض على المشاكل والمظاهرات.\n"
    "يمنع مضايقة الآخرين حتى لو كان مزاحًا.\n"
    "يمنع استخدام (البلوقين) منعًا باتًا وعقوبته الحظر.\n"
    "يمنع نشر التحذيرات أو محتوى تذاكر الدعم.\n"
    "عدم إزعاج الإدارة إلا للضرورة.\n"
    "يمنع المواضيع الخارجة عن الآداب العامة.\n"
    "يمنع طلب الرتب أو التلميح لذلك.\n"
    "يمنع طلب المال أو ما يشابه.\n"
    "يمنع المواضيع السياسية/الدينية/العرقية/العنصرية.\n"
    "يمنع وضع صورة أو اسم مخل بالآداب.\n"
    "يمنع الحرق (إلا البثوث).\n"
    "لكل شات وظيفة — يمنع استخدامه بعكس وظيفته.\n"
    "يمنع إعطاء حسابك لأشخاص آخرين.\n"
    "يمنع البيع والشراء والترويج بجميع أنواعه.\n"
    "يمنع السبام بكل أشكاله.\n\n"
    "**ممنوع** تمنشن تركي أو أي ستريمر/صانع محتوى.\n"
    "يمنع تشفير السب والإهانات بأي شكل.\n"
    "يمنع التدخل بالقرارات الإدارية أو التقليل منها.\n"
    "يمنع انتحال شخصية إداري/ستريمر/رتبة شرفية.\n\n"
    "**ملاحظات**\n"
    f"إذا عندك مشكلة أو شكوى توجه إلى <#{SUPPORT_CHANNEL_ID}>.\n"
    "لسنا مسؤولين عن المشكلات الخارجية من سيرفرات أخرى.\n"
    "لسنا مسؤولين عن الأشخاص الذين لم يطلعوا على القوانين."
)

PUBLIC_CHAT_RULES_TEXT = (
    "**🗨️ قوانين الشات العام**\n\n"
    "الحد المسموح للإيموجيات 15 فقط.\n"
    "الحد المسموح للمنشن 10 فقط.\n"
    "الحد المسموح للحروف 350 وبعدها يحذفها البوت.\n"
    "الحد المسموح للصور حسب حد ديسكورد الطبيعي.\n"
    "مواضيع الحب ممنوعة بأي شكل.\n"
    "يمنع منشن الإدارة العليا.\n"
    "مسموح العربية والإنجليزية فقط (ممنوع لغة غير مفهومة).\n"
    "يمنع فتح المواضيع المشكوك فيها.\n"
    "يمنع تشويه منظر الشات.\n"
    "يمنع قول (أهينك) أو مشابه.\n"
    "ممنوع انتحال شغل الإدارة أو التحدث باسمها."
)

EVENT_CHAT_RULES_TEXT = (
    "**🎉 قوانين شات الفعاليات**\n\n"
    "عدم الاحتجاج أو المظاهرات بجميع أشكالها.\n"
    "عدم التحالف بجميع أشكاله.\n"
    "يمنع الكراهية بجميع أشكالها.\n"
    "يمنع الحقد الطويل (اللعبة للمرح فقط).\n"
    "يمنع التخريب والغش واستغلال الثغرات.\n"
    "ممنوع تفاصيل/أسماء ألعاب داخل قوانين الفعاليات."
)

NEW_TEXT = (
    "🍀 **New (البداية في السيرفر)**\n\n"
    "هنا تتعرف على أقسام السيرفر والأنظمة والقوانين.\n\n"
    "✅ عندك مشكلة / استفسار / شكوى / فتح كلان؟\n"
    f"توجه إلى روم الدعم: <#{SUPPORT_CHANNEL_ID}> وسيكون معك فريق الإدارة.\n\n"
    "رحلة سعيدة يا أسطورة 💛"
)

SOCIAL_TEXT = (
    "🌐 **وسائل التواصل الاجتماعي**\n\n"
    f"{EMOJI_KICK} **[Kick]({LINK_KICK})**\n"
    f"{EMOJI_TWIT} **[Twitter (X)]({LINK_TWITTER})**\n"
    f"{EMOJI_INSTA} **[Instagram]({LINK_INSTAGRAM})**\n"
    f"{EMOJI_WA} **[WhatsApp]({LINK_WHATSAPP})**\n"
    f"{EMOJI_TIKTOK} **[TikTok]({LINK_TIKTOK})**\n"
)

APPLY_TEXT = (
    "📝 **التقديمات**\n\n"
    "اختر نوع التقديم:\n"
    "- **Staff Apply** (إدارة السيرفر)\n"
    "- **Kick Apply** (كيك ستاف)\n\n"
    "**ملاحظات**\n"
    "اختار الرتبة إلي تريد التقديم لها، ونتمنى تجاوب بكل مصداقية.\n"
    "عند القبول سوف يتم إخبارك.\n"
    "وعند عدم القبول قد لا يتم التواصل بسبب كثرة التقديمات.\n"
    "ممنوع طلب القبول من الإدارة."
)

STAFF_TERMS = (
    "🛡️ **استبيان | التقديم على الإدارة**\n\n"
    "الشروط:\n"
    "• تفاعلك كتابيًا وصوتيًا بشكل جيد وتفاعلك مستمر.\n"
    "• سجلك خالي من المشاكل.\n\n"
    "ملاحظات:\n"
    "• في حال انقبلت بتجي لك الرتبة الإدارية.\n"
    "• في حال رفضك ما بتجي الرتبة ولا يتم إخبارك.\n"
    "• يمنع طلب القبول (عقوبات).\n"
    "• تقدر تعيد التقديم لاحقًا.\n"
    "• لفل 30 كتابيًا يرفع نسبة القبول."
)

KICK_TERMS = (
    "🎮 **استبيان | التقديم على كيك ستاف**\n\n"
    "الشروط:\n"
    "• تفاعلك كتابيًا بشكل جيد وتفاعلك مستمر في شات كيك.\n"
    "• سجلك خالي من المشاكل.\n\n"
    "ملاحظات:\n"
    "• في حال انقبلت بتجي لك رتبة كيك ستاف.\n"
    "• في حال رفضك ما بتجي الرتبة ولا يتم إخبارك.\n"
    "• يمنع طلب القبول (عقوبات).\n"
    "• تقدر تعيد التقديم لاحقًا.\n"
    "• لفل 20 كتابيًا يرفع نسبة القبول."
)

DM_ACCEPT_STAFF = (
    "🎉 مبروك!\n"
    "تم **قبولك كإداري** في سيرفر **TurkixG1 Community** 🛡️\n\n"
    "نورت فريق الإدارة 💛\n"
    "التزم بالقوانين وتعاون مع الفريق لخدمة الأعضاء بأفضل شكل."
)

DM_ACCEPT_KICK = (
    "🎉 مبروك!\n"
    "تم **قبولك كـ Kick Staff** في سيرفر **TurkixG1 Community** 🎮\n\n"
    "نورت الفريق 💛\n"
    "التزم بالقوانين وتعاون مع الإدارة."
)

DM_DENY = (
    "شكرًا لتقديمك في **TurkixG1 Community** 💛\n\n"
    "بعد مراجعة طلبك، نعتذر لأنه **لم يتم قبولك هذه المرة**.\n"
    "هذا لا يعني أنك غير مناسب، لكن بسبب كثرة التقديمات والمفاضلة.\n\n"
    "تقدر تعيد التقديم لاحقًا وبالتوفيق 🌟"
)

# =========================
# Helpers
# =========================
def basic_embed(title: str, desc: str, thumb_turki: bool = True) -> discord.Embed:
    e = discord.Embed(title=title, description=desc, color=EMBED_COLOR)
    if thumb_turki and TURKI_IMAGE_URL:
        e.set_thumbnail(url=TURKI_IMAGE_URL)
    return e

def panel_embed() -> discord.Embed:
    e = discord.Embed(title=PANEL_TITLE, description=PANEL_TEXT, color=EMBED_COLOR)
    if TURKI_IMAGE_URL:
        e.set_thumbnail(url=TURKI_IMAGE_URL)  # مكان صورة تركي
    if PANEL_BANNER_URL:
        e.set_image(url=PANEL_BANNER_URL)     # بانر كبير (اختياري)
    return e

def build_review_components(app_type: str, applicant_id: int) -> list[discord.ui.ActionRow]:
    # custom_id يحمل نوع التقديم + آيدي العضو (عشان يشتغل حتى بعد ريستارت)
    accept_id = f"app_accept:{app_type}:{applicant_id}"
    deny_id   = f"app_deny:{app_type}:{applicant_id}"

    row = discord.ui.ActionRow(
        discord.ui.Button(label="قبول", style=discord.ButtonStyle.success, emoji="✅", custom_id=accept_id),
        discord.ui.Button(label="رفض", style=discord.ButtonStyle.danger, emoji="❌", custom_id=deny_id),
    )
    return [row]

# =========================
# Bot setup
# =========================
intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# =========================
# Views (Panel -> Ephemeral responses)
# =========================
class PanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    # Row 0 (3)
    @discord.ui.button(label="Server Rules", style=discord.ButtonStyle.danger, emoji="📜",
                       custom_id="panel_rules", row=0)
    async def rules(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            embed=basic_embed("📜 Server Rules", SERVER_RULES_TEXT),
            view=RulesSubView(),
            ephemeral=True
        )

    @discord.ui.button(label="Read Information", style=discord.ButtonStyle.primary, emoji="🗺️",
                       custom_id="panel_info", row=0)
    async def info(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            embed=basic_embed("🗺️ Read Information", "اختر زر من الأزرار لعرض المحتوى ✅"),
            ephemeral=True
        )

    @discord.ui.button(label="Social Media", style=discord.ButtonStyle.secondary, emoji="🌐",
                       custom_id="panel_social", row=0)
    async def social(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            embed=basic_embed("🌐 Social Media", SOCIAL_TEXT),
            ephemeral=True
        )

    # Row 1 (2) — Roles محذوف
    @discord.ui.button(label="New?", style=discord.ButtonStyle.secondary, emoji="🍀",
                       custom_id="panel_new", row=1)
    async def new(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            embed=basic_embed("🍀 New?", NEW_TEXT),
            ephemeral=True
        )

    @discord.ui.button(label="Apply", style=discord.ButtonStyle.success, emoji="📝",
                       custom_id="panel_apply", row=1)
    async def apply(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            embed=basic_embed("📝 Apply", APPLY_TEXT),
            view=ApplyChooseView(),
            ephemeral=True
        )

class RulesSubView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Public Chat Rules", style=discord.ButtonStyle.secondary,
                       custom_id="rules_public", row=0)
    async def public_rules(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(
            embed=basic_embed("🗨️ Public Chat Rules", PUBLIC_CHAT_RULES_TEXT),
            view=RulesBackView()
        )

    @discord.ui.button(label="Event Chat Rules", style=discord.ButtonStyle.secondary,
                       custom_id="rules_event", row=0)
    async def event_rules(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(
            embed=basic_embed("🎉 Event Chat Rules", EVENT_CHAT_RULES_TEXT),
            view=RulesBackView()
        )

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️",
                       custom_id="rules_back", row=1)
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(
            embed=basic_embed("📜 Server Rules", SERVER_RULES_TEXT),
            view=RulesSubView()
        )

class RulesBackView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️",
                       custom_id="rules_back2")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(
            embed=basic_embed("📜 Server Rules", SERVER_RULES_TEXT),
            view=RulesSubView()
        )

class ApplyChooseView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Staff Apply", style=discord.ButtonStyle.secondary,
                       custom_id="apply_staff", row=0)
    async def staff_apply(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(
            embed=basic_embed("🛡️ Staff Apply", STAFF_TERMS),
            view=TermsView(app_type="staff")
        )

    @discord.ui.button(label="Kick Apply", style=discord.ButtonStyle.secondary,
                       custom_id="apply_kick", row=0)
    async def kick_apply(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(
            embed=basic_embed("🎮 Kick Apply", KICK_TERMS),
            view=TermsView(app_type="kick")
        )

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️",
                       custom_id="apply_back", row=1)
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(
            embed=basic_embed("📝 Apply", APPLY_TEXT),
            view=ApplyChooseView()
        )

class TermsView(discord.ui.View):
    def __init__(self, app_type: str):
        super().__init__(timeout=None)
        self.app_type = app_type  # staff / kick

    @discord.ui.button(label="I have read and agree to the terms",
                       style=discord.ButtonStyle.secondary, emoji="📄",
                       custom_id="terms_agree", row=0)
    async def agree(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self.app_type == "staff":
            await interaction.response.send_modal(StaffModal())
        else:
            await interaction.response.send_modal(KickModal())

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️",
                       custom_id="terms_back", row=1)
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(
            embed=basic_embed("📝 Apply", APPLY_TEXT),
            view=ApplyChooseView()
        )

# =========================
# Modals
# =========================
class StaffModal(discord.ui.Modal, title="Server Staff Application"):
    app_type = discord.ui.TextInput(label="نوع التقديم", default="إدارة السيرفر", max_length=40)
    name = discord.ui.TextInput(label="Name", placeholder="Enter your name", max_length=60)
    age = discord.ui.TextInput(label="Age", placeholder="Enter your age", max_length=3)
    interaction_duration = discord.ui.TextInput(
        label="Duration of your interaction?",
        placeholder="مثال: 6 أشهر / سنة ...",
        max_length=60
    )
    mic = discord.ui.TextInput(label="Do you have interactivity via microphone?",
                              placeholder="Yes / No", max_length=10)
    past_staff = discord.ui.TextInput(
        label="Write names of servers that you was staff on",
        placeholder="Enter server names (optional)",
        style=discord.TextStyle.paragraph,
        required=False,
        max_length=400
    )

    async def on_submit(self, interaction: discord.Interaction):
        data = {
            "نوع التقديم": self.app_type.value,
            "Name": self.name.value,
            "Age": self.age.value,
            "Duration": self.interaction_duration.value,
            "Mic": self.mic.value,
            "Past staff servers": self.past_staff.value if self.past_staff.value else "—",
        }
        await submit_application(interaction, "staff", data)

class KickModal(discord.ui.Modal, title="Kick Staff Application"):
    app_type = discord.ui.TextInput(label="نوع التقديم", default="كيك ستاف", max_length=40)
    name_age = discord.ui.TextInput(label="الاسم والعمر؟", placeholder="أدخل اسمك وعمرك", max_length=80)
    know = discord.ui.TextInput(
        label="كيف عرفت TurkixG1؟",
        placeholder="اكتب كيف تعرفت",
        style=discord.TextStyle.paragraph,
        max_length=300
    )
    kick_knowledge = discord.ui.TextInput(label="ما هي معرفتك للكيك؟", placeholder="مثال: ممتازة/متوسطة",
                                         max_length=80)
    activity = discord.ui.TextInput(label="مدة تفاعلك؟", placeholder="مثال: 3 أشهر ...", max_length=60)
    admin_exp = discord.ui.TextInput(
        label="هل لديك خبرة في الإدارة؟",
        placeholder="إذا نعم اكتب التفاصيل (اختياري)",
        style=discord.TextStyle.paragraph,
        required=False,
        max_length=400
    )

    async def on_submit(self, interaction: discord.Interaction):
        data = {
            "نوع التقديم": self.app_type.value,
            "الاسم/العمر": self.name_age.value,
            "كيف عرفت": self.know.value,
            "معرفة الكيك": self.kick_knowledge.value,
            "مدة التفاعل": self.activity.value,
            "خبرة إدارية": self.admin_exp.value if self.admin_exp.value else "—",
        }
        await submit_application(interaction, "kick", data)

async def submit_application(interaction: discord.Interaction, app_type: str, data: dict):
    # تأكيد للمتقدم (مخفي)
    await interaction.response.send_message("✅ تم استلام طلبك، بالتوفيق!", ephemeral=True)

    ch = interaction.client.get_channel(APPLICATIONS_CHANNEL_ID)
    if not ch:
        return

    lines = "\n".join([f"**{k}:** {v}" for k, v in data.items()])
    e = discord.Embed(title="📩 New Application", description=lines, color=EMBED_COLOR)
    e.add_field(name="User", value=f"{interaction.user.mention} (`{interaction.user.id}`)", inline=False)

    components = build_review_components(app_type, interaction.user.id)
    await ch.send(embed=e, components=components)

# =========================
# Review buttons handler (works after restart)
# =========================
@bot.event
async def on_interaction(interaction: discord.Interaction):
    if interaction.type != discord.InteractionType.component:
        return

    cid = interaction.data.get("custom_id") if interaction.data else None
    if not cid:
        return

    if cid.startswith("app_accept:") or cid.startswith("app_deny:"):
        parts = cid.split(":")
        if len(parts) != 3:
            return

        action = parts[0]          # app_accept or app_deny
        app_type = parts[1]        # staff or kick
        try:
            applicant_id = int(parts[2])
        except ValueError:
            return

        guild = interaction.guild
        member = guild.get_member(applicant_id) if guild else None

        if action == "app_accept":
            # give role
            role_id = STAFF_ROLE_ID if app_type == "staff" else KICK_ROLE_ID
            role = guild.get_role(role_id) if guild else None
            if member and role:
                try:
                    await member.add_roles(role, reason=f"Accepted application: {app_type}")
                except discord.Forbidden:
                    pass

            # DM accept
            if member:
                try:
                    await member.send(DM_ACCEPT_STAFF if app_type == "staff" else DM_ACCEPT_KICK)
                except discord.Forbidden:
                    pass

            # mark message
            if interaction.message and interaction.message.embeds:
                old = interaction.message.embeds[0]
                e2 = discord.Embed.from_dict(old.to_dict())
                e2.add_field(name="✅ القرار", value=f"تم القبول بواسطة {interaction.user.mention}", inline=False)
                await interaction.response.edit_message(embed=e2, components=[])
            else:
                await interaction.response.send_message("✅ تم القبول.", ephemeral=True)
            return

        if action == "app_deny":
            # DM deny
            if member:
                try:
                    await member.send(DM_DENY)
                except discord.Forbidden:
                    pass

            if interaction.message and interaction.message.embeds:
                old = interaction.message.embeds[0]
                e2 = discord.Embed.from_dict(old.to_dict())
                e2.add_field(name="❌ القرار", value=f"تم الرفض بواسطة {interaction.user.mention}", inline=False)
                await interaction.response.edit_message(embed=e2, components=[])
            else:
                await interaction.response.send_message("❌ تم الرفض.", ephemeral=True)
            return

# =========================
# Welcome on join (مثل الصورة)
# =========================
@bot.event
async def on_member_join(member: discord.Member):
    ch = member.guild.get_channel(WELCOME_CHANNEL_ID)
    if not ch:
        return

    e = discord.Embed(title="👋 Welcome!", color=EMBED_COLOR)
    e.description = (
        f"Welcome {member.mention}!\n\n"
        f"💬 **Say Hi in** <#{CHAT_CHANNEL_ID}>\n"
        f"📜 **Check Rules** <#{RULES_CHANNEL_ID}>\n"
        f"🛠️ **Support in** <#{SUPPORT_CHANNEL_ID}>\n\n"
        f"{WELCOME_EMOJI} **استمتع معنا**\n\n"
        f"Member #{member.guild.member_count}"
    )
    # مكان صورة العضو
    e.set_thumbnail(url=member.display_avatar.url)
    await ch.send(embed=e)

# =========================
# Upsert panel message (مرة وحدة)
# =========================
async def upsert_panel_message():
    ch = bot.get_channel(PANEL_CHANNEL_ID)
    if not ch:
        print("Panel channel not found.")
        return

    # يبحث عن آخر رسالة من البوت في آخر 50 رسالة ويحدثها، وإلا يرسل جديدة
    async for msg in ch.history(limit=50):
        if msg.author == bot.user and msg.embeds:
            await msg.edit(embed=panel_embed(), view=PanelView())
            return
    await ch.send(embed=panel_embed(), view=PanelView())

@bot.event
async def on_ready():
    # Persistent views للبانل والتنقل
    bot.add_view(PanelView())
    bot.add_view(RulesSubView())
    bot.add_view(RulesBackView())
    bot.add_view(ApplyChooseView())
    bot.add_view(TermsView(app_type="staff"))  # بس لتسجيل الـ custom_ids
    bot.add_view(TermsView(app_type="kick"))

    print(f"Logged in as {bot.user}")
    await upsert_panel_message()

# =========================
# Run
# =========================
if not TOKEN:
    raise RuntimeError("حط TOKEN في Railway Variables باسم TOKEN.")

bot.run(TOKEN)
