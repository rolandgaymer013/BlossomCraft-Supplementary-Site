from core.extensions import db
from typing import List, Dict
from flask import url_for
from core.Configuration.models.tag import misc_item_tags


class MiscellaneousItem(db.Model):
    """Minecraft Item"""
    id = db.Column(db.Integer(), primary_key=True)  # Integer

    GroupID = db.Column(db.String())

    ItemName = db.Column(db.String())
    ItemNameHTML = db.Column(db.String())
    Notes = db.Column(db.String())
    RawData = db.Column(db.String())
    ItemHuman = db.Column(db.String())
    ItemHTML = db.Column(db.String())

    ItemOrder = db.Column(db.Integer())
    ImageType = db.Column(db.String())

    tags = db.relationship(
        'Tag',
        secondary=misc_item_tags,
        lazy='subquery',
        backref=db.backref('misc_items', lazy=True),
    )

    def to_dict(self, includes: List[str] | str) -> Dict[str, str]:
        retItem = {}
        if includes == "*":
            includes = [col.name for col in self.__table__.columns]
        for inc in includes:
            if inc == "tags":
                retItem["tags"] = [t.name for t in self.tags]
                continue
            retItem[inc] = getattr(self, inc, None)
        return retItem

    def icon_based_image(self) -> str:
        return f"""<img class="w-100" src="{url_for('static', filename=f"images/Misc_Icons/{self.id}.{self.ImageType}")}" data-bs-toggle="tooltip" data-bs-html="true" data-bs-placement="bottom" data-bs-title="<div class='give-preview-text-outer marker'><div class='give-preview-text w-100'><div class='give-preview-text-inner text-start'>{self.ItemHTML.replace('"', '&quot;')}</div></div></div>">"""
